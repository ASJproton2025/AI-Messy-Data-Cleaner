#import files
import streamlit as st
import pandas as pd
import io
import os
import time
from google import genai
from google.genai import types


#api key
API_KEY=os.getenv("GOOGLE_API_KEY")


#prompt to LLM (ASSIGNMENT COMPLIANT)
CLEANING_PROMPT_TEMPLATE="""
You are an expert data assistant.

🎯 OBJECTIVE
Identify messy or inconsistent data, clean it, and clearly explain your reasoning.

📝 TASK

STEP 1: Analyze the messy dataset below.

STEP 2: Clean the data by:
- Fixing casing issues
- Removing or flagging invalid emails
- Standardizing city names
- Handling missing values
- Converting age to numeric format

STEP 3: Generate output in TWO sections ONLY:

SECTION 1: CLEANED DATA (CSV FORMAT)
(You MUST generate this first)
- Only valid CSV
- Header included
- No markdown
- No extra text

SECTION 2: CLEANING EXPLANATION
(You MUST generate this after CSV)
Write 3–5 bullet points explaining:
- Issues in original data
- How they were fixed
- Assumptions made

**MESSY DATA:**
{messy_data}

IMPORTANT:
Return output in this exact format:

---CLEANED_DATA---
<CSV HERE>
---EXPLANATION---
<3-5 BULLET POINTS>
"""


#configuration
st.set_page_config(
	page_title="Messy AI Data Cleaner",
	layout="wide"
)


#streamlit UI
st.title("To clean messy datasets using API keys:")
st.markdown("Paste a csv or any other format like text dataset and let the API clean inconsistencies.")
st.divider()


#left column - input
col_input, col_output=st.columns(2)


with col_input:
	st.header("Input Data:")

	messy_data_str=st.text_area(
		"Paste your messy datasets here(CSV or any other format like text):",
		height=250,
		value="ID, orderDate, customerName, email, city, age\n101, 2023-11-20, Alice J, alice@gmail.com, new delhi, 22\n102, 12/5/2023, Bob K, bob@@mail, mumbai, twenty\n103, Oct 15, 2023, Charlie L, , Bengaluru, 19\n104, 2023/09/01, Diana M, diana@mail.com, bangalore, \n105, Nov-24-2023, Eve N, eve@mail, DELHI, 21"
	)


	if st.button("Clean data with AI", use_container_width=True):
		st.session_state['run_cleaner']=True
	else:
		if 'run_cleaner' not in st.session_state:
			st.session_state['run_cleaner']=False


#core logic
with col_output:
	st.header("AI Output & Results:")

	if st.session_state.get('run_cleaner'):

		if not API_KEY:
			st.error("**GEMINI_API_KEY environment variable not found. Please set it to proceed.**")

		elif not messy_data_str.strip():
			st.warning("Please paste your messy data into the input box.")

		else:
			client=genai.Client(api_key=API_KEY)
			full_prompt=CLEANING_PROMPT_TEMPLATE.format(
				messy_data=messy_data_str.strip()
			)

			with st.spinner("AI is analyzing & cleaning provided datasets..."):

				# ---- SAFE API CALL ----
				try:
					response=client.models.generate_content(
						model='gemini-2.5-flash',
						contents=full_prompt
					)
				except Exception as api_error:
					st.error("API failed. Try again in 10 seconds.")
					st.code(api_error)
					st.stop()

			raw_output=response.text.strip()

			# ---- SPLIT OUTPUT ----
			try:
				csv_part = raw_output.split("---CLEANED_DATA---")[1].split("---EXPLANATION---")[0].strip()

				if "---EXPLANATION---" in raw_output:
					explanation_part = raw_output.split("---EXPLANATION---")[1].strip()
				else:
					explanation_part = "⚠️ AI did not generate explanation."

			except:
				st.error("AI response format incorrect.")
				st.code(raw_output)
				st.stop()


			# ---- AUTO FIX CSV ----
			try:
				lines = csv_part.split("\n")
				header = lines[0]
				expected_cols = header.count(",") + 1

				clean_rows = [header]

				for row in lines[1:]:

					if row.count(",") > expected_cols - 1:
						parts = row.split(",")
						fixed = parts[:expected_cols-1] + [" ".join(parts[expected_cols-1:])]
						row = ",".join(fixed)

					clean_rows.append(row)

				clean_csv = "\n".join(clean_rows)

				df_cleaned = pd.read_csv(io.StringIO(clean_csv))

				st.subheader("Cleaned Data Table:")
				st.dataframe(df_cleaned)

				csv=df_cleaned.to_csv(index=False).encode('utf-8')
				st.download_button(
					label="Download cleaned CSV file",
					data=csv,
					file_name='cleanedData.csv',
					mime='text/csv'
				)

				st.subheader("Cleaning Explanation:")
				st.markdown(explanation_part)

			except Exception as e:
				st.warning("CSV parsing failed. Showing raw output.")
				st.code(raw_output)
