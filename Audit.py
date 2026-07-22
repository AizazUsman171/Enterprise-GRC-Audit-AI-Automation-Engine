# # ----------------------------working----------------------------------

# # Audit.py
# import os
# import json
# import re
# from pathlib import Path
# from fastapi import FastAPI, HTTPException, Request
# from fastapi.responses import JSONResponse
# from pydantic import BaseModel, Field, model_validator
# from pydantic.config import ConfigDict
# from dotenv import load_dotenv
# from openai import OpenAI
# from docx import Document
# from docx.shared import RGBColor, Inches, Pt
# from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_PARAGRAPH_ALIGNMENT
# from docx.enum.section import WD_ORIENT
# from docx.oxml.ns import qn
# from docx.oxml import OxmlElement
# from datetime import datetime

# # Load environment
# load_dotenv()
# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# # FastAPI app
# app = FastAPI()
# REPORTS_DIR = "reports"
# Path(REPORTS_DIR).mkdir(parents=True, exist_ok=True)

# from pdf_generator import (
#     create_report_one_pdf,
#     create_report_two_pdf,
#     create_report_three_pdf,
#     create_report_four_pdf
# )

# # --- Pydantic Models (Dynamic) ---
# class CompanyInfo(BaseModel):
#     model_config = ConfigDict(populate_by_name=True)
#     Company_ID: str = Field(alias="Company ID")
#     Asset_Value: str = Field(alias="Asset Value")
#     Assetname: str = Field(alias="Assetname")

# class CompanyQualitativeRiskCriteriaAcceptance(BaseModel):
#     model_config = ConfigDict(populate_by_name=True, extra='allow')
#     criteria: dict[str, str] = Field(default_factory=dict)
    
#     @model_validator(mode='before')
#     @classmethod
#     def build_criteria(cls, values):
#         if isinstance(values, dict):
#             criteria_dict = {}
#             for k, v in values.items():
#                 if k != 'criteria' and isinstance(v, str):
#                     criteria_dict[k] = v
#             values['criteria'] = criteria_dict
#         return values

# class CompanyQuantitativeRiskCriteria(BaseModel):
#     model_config = ConfigDict(populate_by_name=True, extra='allow')
#     criteria: dict[str, str] = Field(default_factory=dict)
    
#     @model_validator(mode='before')
#     @classmethod
#     def build_criteria(cls, values):
#         if isinstance(values, dict):
#             criteria_dict = {}
#             for k, v in values.items():
#                 if k != 'criteria' and isinstance(v, str):
#                     criteria_dict[k] = v
#             values['criteria'] = criteria_dict
#         return values

# class Quantitative(BaseModel):
#     model_config = ConfigDict(populate_by_name=True)
#     Threat_Agent: str = Field(alias="Threat Agent")
#     Exposure_Factor: int = Field(alias="Exposure Factor (EF) %")
#     Single_Loss_Expectancy: float = Field(alias="Single Loss Expectancy (SLE)")
#     Annual_Rate_of_Occurrence: int = Field(alias="Annual Rate of Occurrence (ARO)")
#     Unit_Per_Frequency: str = Field(alias="Unit Per Frequency (UF)")
#     Total_Unit_Per_Frequency: float = Field(alias="Total Unit Per Frequency (UF Total)")
#     Annualized_Loss_Expectancy: float = Field(alias="Annualized Loss Expectancy (ALE)")

# class InformationSecurityCostBenefitAnalysis(BaseModel):
#     model_config = ConfigDict(populate_by_name=True)
#     Total_Single_Loss_Expectancy: float = Field(alias="Total Single Loss Expectancy (SLE)")
#     Insurance_Contribution: float = Field(alias="Insurance Contribution")
#     Deductible: float = Field(alias="Deductible")
#     Mitigation_Budget: float = Field(alias="Mitigation Budget")
#     Control_Gap: float = Field(alias="Control Gap")
#     Annual_Cost_of_Safeguard: str = Field(alias="Annual Cost of Safeguard (ACS)")
#     Annualized_Loss_Expectancy_After_Safeguard: float = Field(alias="Annualized Loss Expectancy (ALE) After Safeguard")
#     Value_of_Safeguard: float = Field(alias="Value of Safeguard")
#     Safeguard_Total: float = Field(alias="Safeguard Total")

# class Qualitative(BaseModel):
#     model_config = ConfigDict(populate_by_name=True)
#     Threat: str = Field(alias="Threat")
#     Vulnerability: str = Field(alias="Vulnerability")
#     Impact: int = Field(alias="Impact(1-5)")
#     Likelihood: int = Field(alias="Likelihood(1-5)")
#     Controllability: int = Field(alias="Controllability(1-5)")
#     Risk: str = Field(alias="Risk")

# class ReportData(BaseModel):
#     model_config = ConfigDict(populate_by_name=True)
#     Company_Info: CompanyInfo = Field(alias="Company Info")
#     Company_Qualitative_Risk_Criteria_Acceptance: CompanyQualitativeRiskCriteriaAcceptance = Field(
#         alias="Company Qualitative Risk Criteria Acceptance"
#     )
#     Company_Quantitative_Risk_Criteria: CompanyQuantitativeRiskCriteria = Field(
#         alias="Company Quantitative Risk Criteria (Business Impact)"
#     )
#     Quantitative: list[Quantitative]
#     Information_Security_Cost_Benefit_Analysis: list[InformationSecurityCostBenefitAnalysis] = Field(
#         alias="Information Security Cost Benefit Analysis"
#     )
#     Qualitative: list[Qualitative]


# # --- Dynamic Helper Functions ---
# def parse_currency_value(value_str: str) -> float:
#     """Parse currency string to float (e.g., '€ 800.000,00' -> 800000.0)"""
#     try:
#         cleaned = re.sub(r'[€$£\s]', '', value_str)
#         cleaned = cleaned.replace('.', '').replace(',', '.')
#         return float(cleaned)
#     except:
#         return 0.0

# def parse_percentage_range(range_str: str) -> tuple[float, float]:
#     """Parse percentage range (e.g., '0% - 2%' -> (0.0, 2.0))"""
#     try:
#         parts = re.findall(r'\d+\.?\d*', range_str)
#         if len(parts) >= 2:
#             return (float(parts[0]), float(parts[1]))
#         elif len(parts) == 1:
#             return (float(parts[0]), float('inf'))
#         return (0.0, 0.0)
#     except:
#         return (0.0, 0.0)

# def parse_currency_range(range_str: str) -> tuple[float, float]:
#     """Parse currency range (e.g., '€1 - €5 Million' -> (1000000, 5000000))"""
#     try:
#         parts = re.findall(r'\d+\.?\d*', range_str)
#         multiplier = 1
        
#         if 'million' in range_str.lower():
#             multiplier = 1_000_000
#         elif 'billion' in range_str.lower():
#             multiplier = 1_000_000_000
#         elif 'thousand' in range_str.lower() or 'k' in range_str.lower():
#             multiplier = 1_000
        
#         if len(parts) >= 2:
#             return (float(parts[0]) * multiplier, float(parts[1]) * multiplier)
#         elif len(parts) == 1:
#             if '+' in range_str:
#                 return (float(parts[0]) * multiplier, float('inf'))
#             else:
#                 return (0, float(parts[0]) * multiplier)
#         return (0.0, 0.0)
#     except:
#         return (0.0, 0.0)

# def get_quantitative_risk_level(ale: float, criteria: CompanyQuantitativeRiskCriteria) -> str:
#     """Dynamically determine risk level based on company's criteria"""
#     sorted_criteria = []
#     for range_str, level in criteria.criteria.items():
#         lower, upper = parse_currency_range(range_str)
#         sorted_criteria.append((lower, upper, level))
    
#     sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
#     for lower, upper, level in sorted_criteria:
#         if ale >= lower:
#             return level
    
#     return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

# def get_qualitative_status(risk_pct: float, criteria: CompanyQualitativeRiskCriteriaAcceptance) -> str:
#     """Dynamically determine qualitative risk status based on company's criteria"""
#     sorted_criteria = []
#     for range_str, status in criteria.criteria.items():
#         lower, upper = parse_percentage_range(range_str)
#         sorted_criteria.append((lower, upper, status))
    
#     sorted_criteria.sort(key=lambda x: x[0])
    
#     for lower, upper, status in sorted_criteria:
#         if lower <= risk_pct < upper:
#             return status
    
#     return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

# def get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
#     """Calculate qualitative risk percentage"""
#     raw_score = impact * likelihood * (6 - controllability)
#     return min(100.0, (raw_score / 125.0) * 100)

# def build_criteria_description(criteria_dict: dict[str, str], is_quantitative: bool = True) -> str:
#     """Build human-readable criteria description for AI prompts"""
#     if not criteria_dict:
#         return "No criteria defined"
    
#     try:
#         if is_quantitative:
#             items = [f"{range_str} = {level}" for range_str, level in criteria_dict.items()]
#         else:
#             items = [f"{range_str} = {status}" for range_str, status in criteria_dict.items()]
#         return ", ".join(items)
#     except Exception as e:
#         return "Error building criteria"

# # --- DOCX Helper Functions with Times New Roman ---
# def set_times_new_roman(paragraph, size=11):
#     """Set font to Times New Roman for all runs in paragraph"""
#     for run in paragraph.runs:
#         run.font.name = 'Times New Roman'
#         run.font.size = Pt(size)
#         run.font.color.rgb = RGBColor(0, 0, 0)
#         # Ensure font is applied to complex scripts too
#         r = run._element
#         rPr = r.get_or_add_rPr()
#         rFonts = OxmlElement('w:rFonts')
#         rFonts.set(qn('w:ascii'), 'Times New Roman')
#         rFonts.set(qn('w:hAnsi'), 'Times New Roman')
#         rFonts.set(qn('w:cs'), 'Times New Roman')
#         rPr.insert(0, rFonts)

# def add_heading(doc, text, level):
#     """Add heading with Times New Roman"""
#     heading = doc.add_heading(level=level)
#     run = heading.add_run(text)
#     run.font.name = 'Times New Roman'
#     run.font.color.rgb = RGBColor(0, 0, 0)
#     if level == 0:
#         run.font.size = Pt(16)
#         run.bold = True
#         heading.paragraph_format.space_after = Pt(12)
#     elif level == 1:
#         run.font.size = Pt(14)
#         run.bold = True
#         heading.paragraph_format.space_before = Pt(12)
#         heading.paragraph_format.space_after = Pt(6)
#     else:
#         run.font.size = Pt(12)
#         run.bold = True
#         heading.paragraph_format.space_before = Pt(10)
#         heading.paragraph_format.space_after = Pt(4)
#     heading.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
#     heading.paragraph_format.line_spacing = 1.0

# def add_paragraph(doc, text, bold=False, size=11):
#     """Add paragraph with Times New Roman"""
#     p = doc.add_paragraph()
#     run = p.add_run(text)
#     run.font.name = 'Times New Roman'
#     run.font.size = Pt(size)
#     run.font.color.rgb = RGBColor(0, 0, 0)
#     if bold:
#         run.bold = True
#     # Set line spacing to single
#     p.paragraph_format.line_spacing = 1.0
#     p.paragraph_format.space_before = Pt(0)
#     p.paragraph_format.space_after = Pt(6)
#     return p

# def add_bullet_point(doc, text, size=11):
#     """Add bullet point with Times New Roman"""
#     p = doc.add_paragraph(style='List Bullet')
#     run = p.add_run(text)
#     run.font.name = 'Times New Roman'
#     run.font.size = Pt(size)
#     run.font.color.rgb = RGBColor(0, 0, 0)
#     # Set line spacing to single
#     p.paragraph_format.line_spacing = 1.0
#     p.paragraph_format.space_before = Pt(0)
#     p.paragraph_format.space_after = Pt(3)
#     return p

# def add_table(doc, headers, data):
#     """Add table with Times New Roman formatting"""
#     table = doc.add_table(rows=1, cols=len(headers))
#     table.style = 'Table Grid'
    
#     # Header row
#     hdr_cells = table.rows[0].cells
#     for i, h in enumerate(headers):
#         hdr_cells[i].text = h
#         hdr_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
#         for run in hdr_cells[i].paragraphs[0].runs:
#             run.font.name = 'Times New Roman'
#             run.font.size = Pt(11)
#             run.bold = True
#             run.font.color.rgb = RGBColor(0, 0, 0)
    
#     # Data rows
#     for row in data:
#         row_cells = table.add_row().cells
#         for i, cell in enumerate(row):
#             row_cells[i].text = str(cell)
#             row_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
#             for run in row_cells[i].paragraphs[0].runs:
#                 run.font.name = 'Times New Roman'
#                 run.font.size = Pt(11)
#                 run.font.color.rgb = RGBColor(0, 0, 0)
    
#     return table

# def add_spacing(doc, lines=1):
#     """Add spacing between elements"""
#     p = doc.add_paragraph()
#     p.paragraph_format.space_after = Pt(6 * lines)
#     p.paragraph_format.line_spacing = 1.0

# LOGO_PATH = Path(__file__).parent / "assets" / "logo.png"

# def add_logo_if_exists(doc):
#     if LOGO_PATH.exists():
#         paragraph = doc.add_paragraph()
#         paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
#         run = paragraph.add_run()
#         run.add_picture(str(LOGO_PATH), width=Inches(2.0))
#         add_spacing(doc, 1)

# # --- AI Narrative Generators ---
# def _call_openai(prompt: str) -> dict:
#     """Call OpenAI API and return JSON response"""
#     try:
#         response = client.chat.completions.create(
#             model="gpt-4-turbo",
#             messages=[{"role": "user", "content": prompt}],
#             max_tokens=2000,
#             temperature=0.3,
#             response_format={"type": "json_object"}
#         )
#         content = response.choices[0].message.content.strip()
#         result = json.loads(content)
        
#         # Ensure all values are strings
#         for key, value in result.items():
#             if not isinstance(value, str):
#                 result[key] = str(value) if value is not None else ""
        
#         return result
#     except Exception as e:
#         raise RuntimeError(f"OpenAI API error: {e}")

# def generate_ai_for_technical_report(report_data: ReportData) -> dict:
#     """Generate AI content for technical report"""
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     asset_name = report_data.Company_Info.Assetname or "enterprise"
    
#     qual_context = []
#     for qual in report_data.Qualitative:
#         calc_pct = get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
#         provided_pct = float(qual.Risk.rstrip('%'))
#         status = get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
#         qual_context.append({
#             "Threat": qual.Threat,
#             "Vulnerability": qual.Vulnerability,
#             "Impact": qual.Impact,
#             "Likelihood": qual.Likelihood,
#             "Controllability": qual.Controllability,
#             "Calculated_Risk_Pct": round(calc_pct, 1),
#             "Provided_Risk_Pct": round(provided_pct, 1),
#             "Status": status
#         })

#     quant_context = []
#     for q in report_data.Quantitative:
#         risk_level = get_quantitative_risk_level(q.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
#         quant_context.append({
#             "Threat_Agent": q.Threat_Agent,
#             "Exposure_Factor_Pct": q.Exposure_Factor,
#             "SLE": q.Single_Loss_Expectancy,
#             "ARO": q.Annual_Rate_of_Occurrence,
#             "UF": q.Unit_Per_Frequency,
#             "UF_Total": q.Total_Unit_Per_Frequency,
#             "ALE": q.Annualized_Loss_Expectancy,
#             "Risk_Level": risk_level
#         })

#     quant_criteria_desc = build_criteria_description(report_data.Company_Quantitative_Risk_Criteria.criteria, is_quantitative=True)
#     qual_criteria_desc = build_criteria_description(report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria, is_quantitative=False)

#     prompt = f"""
# You are a senior risk engineer. Generate professional analysis content for a technical risk assessment report.

# COMPANY CONTEXT:
# - Company ID: {report_data.Company_Info.Company_ID}
# - Asset Value: {report_data.Company_Info.Asset_Value}
# - Asset Type: {asset_name}

# RISK CRITERIA:
# - Quantitative: {quant_criteria_desc}
# - Qualitative: {qual_criteria_desc}

# FINANCIAL DATA:
# - Total ALE Before: €{total_ale:,.2f}
# - ALE After Safeguard: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}
# - Mitigation Budget: €{cb.Mitigation_Budget:,.2f}
# - Value of Safeguard: €{cb.Value_of_Safeguard:,.2f}

# THREATS:
# {json.dumps(quant_context, indent=2)}

# QUALITATIVE RISKS:
# {json.dumps(qual_context, indent=2)}

# Generate JSON with bullet-pointed interpretations:
# {{
#   "likelihood_interpretation": "string with bullet points starting with •",
#   "sle_interpretation": "string with bullet points starting with •",
#   "mitigation_interpretation": "string with bullet points starting with •",
#   "qualitative_interpretation": "string with bullet points starting with •",
#   "five_year_projection": "string with bullet points starting with •",
#   "key_recommendations": "string with 3-5 bullet points starting with •, each addressing specific threats by name and their risk levels with actionable steps",
#   "risk_acceptance_statement": "2-3 sentences explaining which specific threats exceed acceptable thresholds and why mitigation is critical based on company criteria"
# }}

# REQUIREMENTS:
# - Each field should contain 2-4 bullet points starting with • (except key_recommendations: 3-5 points)
# - Each bullet should be a complete sentence with specific data
# - Reference actual threat names and amounts from the data
# - Be concise but analytical
# - Focus on business impact and risk levels according to company criteria
# - key_recommendations should be specific to the identified threats, not generic advice
# - risk_acceptance_statement should reference specific risk levels and acceptance criteria
# """
#     return _call_openai(prompt)

# def generate_ai_for_professional_report(report_data: ReportData) -> dict:
#     """Generate AI content for professional report"""
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     asset_name = report_data.Company_Info.Assetname or "the client"

#     threat_details = []
#     for q in report_data.Quantitative:
#         risk_level = get_quantitative_risk_level(q.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
#         threat_details.append({
#             "Threat": q.Threat_Agent,
#             "EF": q.Exposure_Factor,
#             "SLE": q.Single_Loss_Expectancy,
#             "ARO": q.Annual_Rate_of_Occurrence,
#             "ALE": q.Annualized_Loss_Expectancy,
#             "Risk_Level": risk_level
#         })
    
#     # Gather vulnerability context for compensatory controls
#     qual_vulnerabilities = []
#     for qual in report_data.Qualitative:
#         qual_vulnerabilities.append({
#             "Threat": qual.Threat,
#             "Vulnerability": qual.Vulnerability
#         })

#     prompt = f"""
# Generate professional risk analysis content.

# COMPANY: {asset_name}
# ASSET VALUE: {report_data.Company_Info.Asset_Value}
# TOTAL ALE: €{total_ale:,.2f}
# ALE AFTER SAFEGUARD: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}
# MITIGATION BUDGET: €{cb.Mitigation_Budget:,.2f}
# ROI: {cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0:.2f}x

# THREATS:
# {json.dumps(threat_details, indent=2)}

# VULNERABILITIES:
# {json.dumps(qual_vulnerabilities, indent=2)}

# Generate JSON:
# {{
#   "executive_summary": "2-3 sentence overview of risk posture",
#   "quantitative_insights": "string with bullet points starting with • analyzing each threat",
#   "mitigation_justification": "string with bullet points starting with • explaining ROI and safeguard value",
#   "recommendations": "string with bullet points starting with • providing 3-5 specific actions",
#   "compensatory_controls": "2-3 sentences describing specific compensatory controls or work-arounds that address the identified threats (e.g., for Insider Threat: access monitoring; for Ransomware: backup protocols; for Data Breach: encryption and DLP)"
# }}

# Keep it professional, data-driven, and actionable. Compensatory controls should be specific to the threats identified.
# """
#     return _call_openai(prompt)

# def generate_ai_for_executive_report(report_data: ReportData) -> dict:
#     """Generate AI content for executive report"""
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     asset_name = report_data.Company_Info.Assetname or "the organization"

#     top_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)[:3]
#     top_threats_detail = []
#     for t in top_threats:
#         risk_level = get_quantitative_risk_level(t.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
#         top_threats_detail.append(f"{t.Threat_Agent} (ALE: €{t.Annualized_Loss_Expectancy:,.0f}, Risk: {risk_level})")

#     prompt = f"""
# Generate executive-level risk report content for {asset_name}.

# KEY METRICS:
# - Total ALE: €{total_ale:,.2f}
# - ALE After Safeguard: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}
# - Mitigation Budget: €{cb.Mitigation_Budget:,.2f}
# - Annual Savings: €{cb.Value_of_Safeguard:,.2f}

# TOP THREATS:
# {chr(10).join(top_threats_detail)}

# Generate JSON:
# {{
#   "executive_summary": "2-3 sentence high-level overview",
#   "key_findings": "string with bullet points starting with • highlighting top 3 threats",
#   "financial_impact": "2-3 sentences explaining cost vs benefit",
#   "key_recommendations": "string with bullet points starting with • providing 3-5 strategic actions"
# }}

# Tone: Executive-level, concise, strategic. Focus on business impact and ROI.
# """
#     return _call_openai(prompt)


# # --- Report Generators (DOCX) ---
# def create_report_one(report_data: ReportData, output_path: Path, ai_text: dict):
#     """Technical Risk Assessment Report"""
#     doc = Document()
#     add_logo_if_exists(doc)
    
#     # Title
#     title = doc.add_heading(level=0)
#     title_run = title.add_run("Technical Risk Assessment Report")
#     title_run.font.name = 'Times New Roman'
#     title_run.font.size = Pt(16)
#     title_run.bold = True
#     title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
#     title.paragraph_format.space_after = Pt(12)
#     add_spacing(doc, 1)

#     # 1. Company Overview
#     add_heading(doc, "1. Company Overview", 1)
#     add_bullet_point(doc, f"Company Name: {report_data.Company_Info.Company_ID}")
#     add_bullet_point(doc, f"Asset Value: {report_data.Company_Info.Asset_Value}")
#     add_bullet_point(doc, f"Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}")
    
#     add_paragraph(doc, "This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.")
#     add_spacing(doc, 1)

#     # 2. Quantitative Risk Assessment
#     add_heading(doc, "2. Quantitative Risk Assessment", 1)

#     # 2.1 Risk Calculations
#     add_heading(doc, "2.1 Risk Calculations", 2)
#     add_paragraph(doc, "The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:")
    
#     add_bullet_point(doc, "Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)")
#     add_bullet_point(doc, "Annualized Loss Expectancy (ALE): ALE = SLE × ARO")
#     add_spacing(doc, 1)

#     q_data = []
#     total_ale_before = 0
#     for q in report_data.Quantitative:
#         sle = q.Single_Loss_Expectancy
#         ale = q.Annualized_Loss_Expectancy
#         risk_level = get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
#         total_ale_before += ale
#         q_data.append([
#             q.Threat_Agent,
#             f"{q.Exposure_Factor}%",
#             f"€{sle:,.0f}",
#             str(q.Annual_Rate_of_Occurrence),
#             f"€{ale:,.0f}",
#             risk_level
#         ])
    
#     add_table(doc, ['Threat Agent', 'EF (%)', 'SLE (€)', 'ARO', 'ALE (€)', 'Risk Level'], q_data)
#     add_spacing(doc, 1)
    
#     p = add_paragraph(doc, f"Total ALE Before Safeguard: €{total_ale_before:,.0f}", bold=True)
#     add_spacing(doc, 1)

#     # 2.2 Likelihood
#     add_heading(doc, "2.2 Likelihood of Occurrence", 2)
#     add_paragraph(doc, "The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.")
#     add_spacing(doc, 1)
    
#     likelihood_data = []
#     for q in report_data.Quantitative:
#         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
#         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
#     add_table(doc, ['Threat Agent', 'ARO (per year)', 'Likelihood (%)'], likelihood_data)
#     add_spacing(doc, 1)
    
#     add_paragraph(doc, "Interpretation:", bold=True)
#     likelihood_text = ai_text.get("likelihood_interpretation", "")
#     for line in likelihood_text.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 1)

#     # 2.3 SLE Impact
#     add_heading(doc, "2.3 Immediate Cost Impact (SLE)", 2)
#     add_paragraph(doc, "The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.")
#     add_spacing(doc, 1)
    
#     sle_data = [[q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"] for q in report_data.Quantitative]
#     add_table(doc, ['Threat Agent', 'SLE (€)'], sle_data)
#     add_spacing(doc, 1)
    
#     add_paragraph(doc, "Interpretation:", bold=True)
#     sle_text = ai_text.get("sle_interpretation", "")
#     for line in sle_text.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 1)

#     # 2.4 Mitigation Impact
#     add_heading(doc, "2.4 Risk Mitigation and Financial Impact", 2)
#     add_paragraph(doc, "Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:")
#     add_spacing(doc, 1)
    
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     mitigation_data = [
#         ["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"],
#         ["Deductible", f"€{cb.Deductible:,.0f}"],
#         ["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"],
#         ["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"],
#         ["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"],
#         ["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"]
#     ]
#     add_table(doc, ["Parameter", "Value (€)"], mitigation_data)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Interpretation:", bold=True)
#     mitigation_text = ai_text.get("mitigation_interpretation", "")
#     for line in mitigation_text.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 3. Qualitative Assessment
#     add_heading(doc, "3. Qualitative Risk Assessment", 1)
#     add_paragraph(doc, "The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability")
#     add_spacing(doc, 2)
    
#     qual_data = []
#     for qual in report_data.Qualitative:
#         calc_pct = get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
#         provided_pct = float(qual.Risk.rstrip('%'))
#         status = get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
#         risk_score = qual.Impact * qual.Likelihood * qual.Controllability
#         qual_data.append([
#             qual.Threat,
#             qual.Vulnerability,
#             str(qual.Impact),
#             str(qual.Likelihood),
#             str(qual.Controllability),
#             str(risk_score),
#             status
#         ])
#     add_table(doc, [
#         "Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"
#     ], qual_data)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Interpretation:", bold=True)
#     qual_text = ai_text.get("qualitative_interpretation", "")
#     for line in qual_text.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 4. Risk Acceptance Criteria
#     add_heading(doc, "4. Risk Acceptance", 1)
#     add_spacing(doc, 1)
    
#     add_heading(doc, "4.1 Qualitative Risk Acceptance", 2)
#     add_paragraph(doc, "The company's qualitative risk acceptance criteria are defined as follows:")
#     add_spacing(doc, 1)
    
#     qual_criteria_data = []
#     for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
#         qual_criteria_data.append([range_str, status])
#     add_table(doc, ["Risk Percentage", "Acceptance Level"], qual_criteria_data)
#     add_spacing(doc, 2)
    
#     add_heading(doc, "4.2 Quantitative Business Impact", 2)
#     add_paragraph(doc, "The company's quantitative risk criteria based on business impact are:")
#     add_spacing(doc, 1)
    
#     quant_criteria_data = []
#     for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
#         quant_criteria_data.append([range_str, level])
#     add_table(doc, ["Business Impact (€)", "Risk Level"], quant_criteria_data)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Interpretation:", bold=True)
#     add_bullet_point(doc, f"Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)}' risk category.")
#     risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
#     add_paragraph(doc, risk_acceptance_text)
#     add_spacing(doc, 2)

#     # 5. Expected Losses Over 5 Years
#     add_heading(doc, "5. Expected Losses Over 5-Year Horizon", 1)
#     add_paragraph(doc, "The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:")
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Analysis:", bold=True)
#     five_year_text = ai_text.get("five_year_projection", "")
#     for line in five_year_text.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 6. Summary and Recommendations
#     add_heading(doc, "6. Summary and Recommendations", 1)
#     add_spacing(doc, 1)
    
#     # Highest risks
#     sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
#     add_paragraph(doc, "Highest Priority Risks:", bold=True)
#     for i, threat in enumerate(sorted_threats[:3], 1):
#         risk_level = get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
#         add_bullet_point(doc, f"{threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}")
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Key Recommendations:", bold=True)
#     add_bullet_point(doc, f"Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.")
    
#     # Add AI-generated specific recommendations
#     key_recs_text = ai_text.get("key_recommendations", "")
#     for line in key_recs_text.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)

#     doc.save(output_path)

# def create_report_two(report_data: ReportData, output_path: Path, ai_text: dict):
#     """Professional Analysis Report"""
#     doc = Document()
#     add_logo_if_exists(doc)
    
#     # Title
#     title = doc.add_heading(level=0)
#     title_run = title.add_run("Professional Analysis Report")
#     title_run.font.name = 'Times New Roman'
#     title_run.font.size = Pt(16)
#     title_run.bold = True
#     title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
#     add_spacing(doc, 1)

#     # 1. Executive Summary
#     add_heading(doc, "1. Executive Summary", 1)
#     add_paragraph(doc, ai_text.get("executive_summary", ""))
#     add_spacing(doc, 2)

#     # 2. Risk Findings and Insights
#     add_heading(doc, "2. Risk Findings and Insights", 1)
#     add_spacing(doc, 1)

#     # 2.1 Quantitative Risk Assessment
#     add_heading(doc, "2.1 Quantitative Risk Assessment", 2)
#     add_paragraph(doc, "The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:")
#     add_spacing(doc, 2)
    
#     q_data = []
#     total_ale = 0
#     for q in report_data.Quantitative:
#         ale = q.Annualized_Loss_Expectancy
#         risk_level = get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
#         total_ale += ale
#         q_data.append([
#             q.Threat_Agent,
#             f"{q.Exposure_Factor}%",
#             f"€{q.Single_Loss_Expectancy:,.0f}",
#             str(q.Annual_Rate_of_Occurrence),
#             f"€{ale:,.0f}",
#             risk_level
#         ])
#     add_table(doc, ['Threat Agent', 'EF (%)', 'SLE (€)', 'ARO', 'ALE (€)', 'Risk Level'], q_data)
#     add_spacing(doc, 1)
    
#     add_paragraph(doc, f"Total ALE Before Safeguard: €{total_ale:,.0f}", bold=True)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Quantitative Analysis:", bold=True)
#     quant_insights = ai_text.get("quantitative_insights", "")
#     for line in quant_insights.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 2.2 Likelihood Analysis
#     add_heading(doc, "2.2 Likelihood of Occurrence", 2)
#     add_paragraph(doc, "The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:")
#     add_spacing(doc, 2)
    
#     likelihood_data = []
#     for q in report_data.Quantitative:
#         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
#         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
#     add_table(doc, ['Threat Agent', 'ARO (per year)', 'Likelihood (%)'], likelihood_data)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Interpretation:", bold=True)
#     for q in report_data.Quantitative:
#         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
#         add_bullet_point(doc, f"The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.")
#     add_spacing(doc, 2)

#     # 2.3 Risk Mitigation and Financial Impact
#     add_heading(doc, "2.3 Risk Mitigation and Financial Impact", 2)
#     add_paragraph(doc, "The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:")
#     add_spacing(doc, 2)
    
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     mitigation_data = [
#         ["ALE Before Safeguard", f"€{total_ale:,.0f}"],
#         ["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"],
#         ["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"],
#         ["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"],
#         ["ROI", f"{cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0:.2f}x"]
#     ]
#     add_table(doc, ["Metric", "Value (€)"], mitigation_data)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Financial Justification:", bold=True)
#     mitigation_just = ai_text.get("mitigation_justification", "")
#     for line in mitigation_just.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 3. Recommendations
#     add_heading(doc, "3. Recommendations", 1)
#     add_paragraph(doc, "Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:")
#     add_spacing(doc, 2)
    
#     recs = ai_text.get("recommendations", "")
#     for line in recs.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 4. Conclusion
#     add_heading(doc, "4. Conclusion", 1)
#     add_paragraph(doc, f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.")

#     doc.save(output_path)

# def create_report_three(report_data: ReportData, output_path: Path, ai_text: dict):
#     """Executive Report"""
#     doc = Document()
#     add_logo_if_exists(doc)
    
#     # Title
#     title = doc.add_heading(level=0)
#     title_run = title.add_run("Executive Report")
#     title_run.font.name = 'Times New Roman'
#     title_run.font.size = Pt(16)
#     title_run.bold = True
#     title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
#     add_spacing(doc, 1)

#     # 1. Executive Summary
#     add_heading(doc, "1. Executive Summary", 1)
#     add_paragraph(doc, ai_text.get("executive_summary", ""))
#     add_spacing(doc, 2)

#     # 2. Key Findings
#     add_heading(doc, "2. Key Findings", 1)
#     add_paragraph(doc, "The following table summarizes the most critical risks facing the organization:")
#     add_spacing(doc, 2)
    
#     findings_data = []
#     for q in report_data.Quantitative:
#         risk_level = get_quantitative_risk_level(
#             q.Annualized_Loss_Expectancy,
#             report_data.Company_Quantitative_Risk_Criteria
#         )
#         findings_data.append([
#             q.Threat_Agent,
#             f"€{q.Single_Loss_Expectancy:,.0f}",
#             f"€{q.Annualized_Loss_Expectancy:,.0f}",
#             risk_level
#         ])
#     add_table(doc, ["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"], findings_data)
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Key Risk Insights:", bold=True)
#     key_findings = ai_text.get("key_findings", "")
#     for line in key_findings.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 3. Financial Impact
#     add_heading(doc, "3. Financial Impact", 1)
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
#     add_paragraph(doc, ai_text.get("financial_impact", ""))
#     add_spacing(doc, 2)
    
#     add_paragraph(doc, "Financial Summary:", bold=True)
#     add_bullet_point(doc, f"Current Annual Risk Exposure: €{total_ale:,.0f}")
#     add_bullet_point(doc, f"Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}")
#     add_bullet_point(doc, f"Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}")
#     add_bullet_point(doc, f"Annual Savings: €{cb.Value_of_Safeguard:,.2f}")
#     add_bullet_point(doc, f"Return on Investment: {cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0:.2f}x")
#     add_spacing(doc, 2)

#     # 4. Key Recommendations
#     add_heading(doc, "4. Key Recommendations", 1)
#     add_paragraph(doc, "The following strategic actions are recommended for Board approval:")
#     add_spacing(doc, 2)
    
#     recs = ai_text.get("key_recommendations", "")
#     for line in recs.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
#     add_spacing(doc, 2)

#     # 5. Conclusion
#     add_heading(doc, "5. Conclusion", 1)
#     add_paragraph(doc, f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.")

#     doc.save(output_path)

# def create_report_four(report_data: ReportData, output_path: Path, ai_text: dict):
#     """Risk Acceptance Form - Professional Layout"""
#     doc = Document()
#     section = doc.sections[0]
#     section.orientation = WD_ORIENT.LANDSCAPE
#     section.page_width = Inches(11)
#     section.page_height = Inches(8.5)
#     section.left_margin = Inches(0.75)
#     section.right_margin = Inches(0.75)
#     section.top_margin = Inches(0.75)
#     section.bottom_margin = Inches(0.75)

#     add_logo_if_exists(doc)
    
#     # Title with underline
#     title = doc.add_heading(level=0)
#     title_run = title.add_run("Risk Acceptance Form")
#     title_run.font.name = 'Times New Roman'
#     title_run.font.size = Pt(18)
#     title_run.bold = True
#     title_run.underline = True
#     title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
#     add_spacing(doc, 1)
    
#     # Header Information Table
#     header_table = doc.add_table(rows=3, cols=2)
#     header_table.style = 'Table Grid'
#     header_cells = [
#         (0, 0, "Company Name:", report_data.Company_Info.Company_ID.strip('{}')),
#         (1, 0, "Date Generated:", datetime.now().strftime('%d/%m/%Y')),
#         (2, 0, "Generated By:", "CETBIX SECURITY SYSTEM")
#     ]
    
#     for row, col, label, value in header_cells:
#         cell_label = header_table.rows[row].cells[0]
#         cell_value = header_table.rows[row].cells[1]
#         cell_label.text = label
#         cell_value.text = value
        
#         # Format label cell
#         for paragraph in cell_label.paragraphs:
#             for run in paragraph.runs:
#                 run.font.name = 'Times New Roman'
#                 run.font.size = Pt(11)
#                 run.bold = True
        
#         # Format value cell
#         for paragraph in cell_value.paragraphs:
#             for run in paragraph.runs:
#                 run.font.name = 'Times New Roman'
#                 run.font.size = Pt(11)
        
#         # No shading - keep it clean with only black borders
#         pass
    
#     add_spacing(doc, 2)

#     # Risk Details Section
#     add_heading(doc, "Risk Details", 2)
#     threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    
#     risk_table = doc.add_table(rows=4, cols=2)
#     risk_table.style = 'Table Grid'
    
#     risk_data = [
#         ("Identified Risk(s):", threats),
#         ("Observation:", f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties."),
#         ("Annual Financial Impact:", f"€{total_ale:,.2f}"),
#         ("Duration of Acceptance:", "12 months from date of signature, unless renewed.")
#     ]
    
#     for i, (label, value) in enumerate(risk_data):
#         risk_table.rows[i].cells[0].text = label
#         risk_table.rows[i].cells[1].text = value
        
#         # Format cells
#         for cell in risk_table.rows[i].cells:
#             for paragraph in cell.paragraphs:
#                 for run in paragraph.runs:
#                     run.font.name = 'Times New Roman'
#                     run.font.size = Pt(11)
        
#         # Bold label column
#         for run in risk_table.rows[i].cells[0].paragraphs[0].runs:
#             run.bold = True
        
#         # No shading - keep it clean with only black borders
#         pass
    
#     # Set column widths
#     risk_table.columns[0].width = Inches(2.5)
#     risk_table.columns[1].width = Inches(6.5)
    
#     add_spacing(doc, 2)

#     # Mitigation Section
#     add_heading(doc, "Mitigation Strategy", 2)
#     add_paragraph(doc, "Recommended Mitigation Actions:", bold=True, size=11)
#     recs = ai_text.get("recommendations", "")
#     for line in recs.split("•"):
#         line = line.strip()
#         if line:
#             add_bullet_point(doc, line)
    
#     add_spacing(doc, 1)
#     add_paragraph(doc, "Compensatory Controls / Work Around:", bold=True, size=11)
#     compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
#     add_paragraph(doc, compensatory_text)
#     add_spacing(doc, 2)

#     # CISO & CIO Recommendation Section
#     add_heading(doc, "CISO & CIO Recommendation", 2)
#     add_paragraph(doc, "Please select the recommended action:")
    
#     # Checkbox options
#     checkbox_p = doc.add_paragraph()
#     checkbox_run = checkbox_p.add_run("☐ Create New Control(s)     ☐ Avoid Risk     ☐ Fix Current Control(s)     ☐ Accept Risk     ☐ Transfer Risk")
#     checkbox_run.font.name = 'Times New Roman'
#     checkbox_run.font.size = Pt(11)
    
#     add_paragraph(doc, "If transferring risk, enter the party name: _________________________________________________")
#     add_spacing(doc, 1)
    
#     # CISO/CIO Signature Table
#     ciso_table = doc.add_table(rows=3, cols=4)
#     ciso_table.style = 'Table Grid'
    
#     ciso_table.rows[0].cells[0].text = "Role"
#     ciso_table.rows[0].cells[1].text = "Name"
#     ciso_table.rows[0].cells[2].text = "Signature"
#     ciso_table.rows[0].cells[3].text = "Date"
    
#     ciso_table.rows[1].cells[0].text = "CISO"
#     ciso_table.rows[2].cells[0].text = "CIO"
    
#     # Format header row
#     for cell in ciso_table.rows[0].cells:
#         for paragraph in cell.paragraphs:
#             for run in paragraph.runs:
#                 run.font.name = 'Times New Roman'
#                 run.font.size = Pt(11)
#                 run.bold = True
#             paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
#         # No shading - keep it clean with only black borders
    
#     # Format data rows
#     for i in [1, 2]:
#         for cell in ciso_table.rows[i].cells:
#             for paragraph in cell.paragraphs:
#                 for run in paragraph.runs:
#                     run.font.name = 'Times New Roman'
#                     run.font.size = Pt(11)
#             # Add height for signatures
#             cell._element.get_or_add_tcPr().append(OxmlElement('w:tcW'))
    
#     # Set column widths
#     ciso_table.columns[0].width = Inches(1.2)
#     ciso_table.columns[1].width = Inches(2.5)
#     ciso_table.columns[2].width = Inches(2.5)
#     ciso_table.columns[3].width = Inches(1.5)
    
#     add_spacing(doc, 2)

#     # Management Approval Section
#     add_heading(doc, "Management Review & Approval", 2)
#     add_paragraph(doc, "Please provide your feedback on the following questions:", bold=True, size=11)
#     add_spacing(doc, 1)
    
#     # Questions table
#     questions_table = doc.add_table(rows=4, cols=2)
#     questions_table.style = 'Table Grid'
    
#     questions_data = [
#         ("Question", "Response"),
#         ("Do you agree with the identified risk?\nIf NO, please explain:", ""),
#         ("Do you agree with the recommendations?\nIf NO, please explain:", ""),
#         ("Alternative mitigation options\n(if any):", "")
#     ]
    
#     for i, (question, response) in enumerate(questions_data):
#         questions_table.rows[i].cells[0].text = question
#         questions_table.rows[i].cells[1].text = response
        
#         # Format cells
#         for paragraph in questions_table.rows[i].cells[0].paragraphs:
#             for run in paragraph.runs:
#                 run.font.name = 'Times New Roman'
#                 run.font.size = Pt(10)
#                 if i == 0:
#                     run.bold = True
        
#         # Header row formatting
#         if i == 0:
#             for cell in questions_table.rows[i].cells:
#                 paragraph = cell.paragraphs[0]
#                 paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
#                 # No shading - keep it clean with only black borders
    
#     # Set column widths
#     questions_table.columns[0].width = Inches(3.5)
#     questions_table.columns[1].width = Inches(5.5)
    
#     add_spacing(doc, 2)

#     # Final Acknowledgement
#     acknowledgement_p = doc.add_paragraph()
#     ack_run = acknowledgement_p.add_run("ACKNOWLEDGEMENT: Signing below constitutes acknowledgement and acceptance of the risk outlined above. Please stamp this document to seal acceptance.")
#     ack_run.font.name = 'Times New Roman'
#     ack_run.font.size = Pt(11)
#     ack_run.bold = True
#     acknowledgement_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
#     add_spacing(doc, 1)
    
#     # Signature Table
#     sig_table = doc.add_table(rows=4, cols=4)
#     sig_table.style = 'Table Grid'
    
#     sig_table.rows[0].cells[0].text = "Role"
#     sig_table.rows[0].cells[1].text = "Name"
#     sig_table.rows[0].cells[2].text = "Signature"
#     sig_table.rows[0].cells[3].text = "Date"
    
#     sig_table.rows[1].cells[0].text = "Data Owner"
#     sig_table.rows[2].cells[0].text = "Risk Owner"
#     sig_table.rows[3].cells[0].text = "Management"
    
#     # Format header row
#     for cell in sig_table.rows[0].cells:
#         for paragraph in cell.paragraphs:
#             for run in paragraph.runs:
#                 run.font.name = 'Times New Roman'
#                 run.font.size = Pt(11)
#                 run.bold = True
#             paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
#         # No shading - keep it clean with only black borders
    
#     # Format data rows
#     for i in [1, 2, 3]:
#         for cell in sig_table.rows[i].cells:
#             for paragraph in cell.paragraphs:
#                 for run in paragraph.runs:
#                     run.font.name = 'Times New Roman'
#                     run.font.size = Pt(11)
    
#     # Set column widths
#     sig_table.columns[0].width = Inches(1.2)
#     sig_table.columns[1].width = Inches(2.5)
#     sig_table.columns[2].width = Inches(2.5)
#     sig_table.columns[3].width = Inches(1.5)

#     doc.save(output_path)


# # --- Report Generation ---
# def generate_reports(report_data: ReportData):
#     """Generate all reports with AI-generated content."""
#     clean_id = report_data.Company_Info.Company_ID.strip("{}")
#     company_dir = Path(REPORTS_DIR) / clean_id
#     company_dir.mkdir(parents=True, exist_ok=True)

#     # Generate specialized AI narratives with FULL data context
#     ai_technical = generate_ai_for_technical_report(report_data)
#     ai_professional = generate_ai_for_professional_report(report_data)
#     ai_executive = generate_ai_for_executive_report(report_data)

#     # DOCX paths
#     docx1 = company_dir / "Technical_Risk_Assessment.docx"
#     docx2 = company_dir / "Professional_Analysis.docx"
#     docx3 = company_dir / "Executive_Report.docx"
#     docx4 = company_dir / "Risk_Acceptance_Form.docx"

#     # Generate DOCX
#     create_report_one(report_data, docx1, ai_technical)
#     create_report_two(report_data, docx2, ai_professional)
#     create_report_three(report_data, docx3, ai_executive)
#     create_report_four(report_data, docx4, ai_professional)

#     # PDF paths
#     pdf1 = company_dir / "Technical_Risk_Assessment.pdf"
#     pdf2 = company_dir / "Professional_Analysis.pdf"
#     pdf3 = company_dir / "Executive_Report.pdf"
#     pdf4 = company_dir / "Risk_Acceptance_Form.pdf"

#     # Generate PDF
#     create_report_one_pdf(report_data, str(pdf1), ai_technical)
#     create_report_two_pdf(report_data, str(pdf2), ai_professional)
#     create_report_three_pdf(report_data, str(pdf3), ai_executive)
#     create_report_four_pdf(report_data, str(pdf4), ai_professional)

#     return {
#         "report_1_docx": str(docx1),
#         "report_2_docx": str(docx2),
#         "report_3_docx": str(docx3),
#         "report_4_docx": str(docx4),
#         "report_1_pdf": str(pdf1),
#         "report_2_pdf": str(pdf2),
#         "report_3_pdf": str(pdf3),
#         "report_4_pdf": str(pdf4),
#     }

# # --- FastAPI Endpoint ---
# @app.post("/generate_reports/")
# async def generate_reports_endpoint(request: Request):
#     try:
#         data = await request.json()
#         report_data = ReportData(**data)
#         result = generate_reports(report_data)
#         return JSONResponse(content=result)
#     except Exception as e:
#         import traceback
#         error_details = traceback.format_exc()
#         print("ERROR TRACEBACK:")
#         print(error_details)
#         raise HTTPException(status_code=500, detail=f"Report generation failed: {str(e)}")

        # -----------------updated  with document sending-------------------

import os
import json
import re
import base64
from pathlib import Path
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, model_validator
from pydantic.config import ConfigDict
from dotenv import load_dotenv
from openai import OpenAI
from docx import Document
from docx.shared import RGBColor, Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_PARAGRAPH_ALIGNMENT
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from datetime import datetime

# Load environment
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# FastAPI app
app = FastAPI()
REPORTS_DIR = "reports"
Path(REPORTS_DIR).mkdir(parents=True, exist_ok=True)

from pdf_generator import (
    create_report_one_pdf,
    create_report_two_pdf,
    create_report_three_pdf,
    create_report_four_pdf
)

# --- Pydantic Models (Dynamic) ---
class CompanyInfo(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    Company_ID: str = Field(alias="Company ID")
    Asset_Value: str = Field(alias="Asset Value")
    Assetname: str = Field(alias="Assetname")

class CompanyQualitativeRiskCriteriaAcceptance(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra='allow')
    criteria: dict[str, str] = Field(default_factory=dict)
    
    @model_validator(mode='before')
    @classmethod
    def build_criteria(cls, values):
        if isinstance(values, dict):
            criteria_dict = {}
            for k, v in values.items():
                if k != 'criteria' and isinstance(v, str):
                    criteria_dict[k] = v
            values['criteria'] = criteria_dict
        return values

class CompanyQuantitativeRiskCriteria(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra='allow')
    criteria: dict[str, str] = Field(default_factory=dict)
    
    @model_validator(mode='before')
    @classmethod
    def build_criteria(cls, values):
        if isinstance(values, dict):
            criteria_dict = {}
            for k, v in values.items():
                if k != 'criteria' and isinstance(v, str):
                    criteria_dict[k] = v
            values['criteria'] = criteria_dict
        return values

class Quantitative(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    Threat_Agent: str = Field(alias="Threat Agent")
    Exposure_Factor: int = Field(alias="Exposure Factor (EF) %")
    Single_Loss_Expectancy: float = Field(alias="Single Loss Expectancy (SLE)")
    Annual_Rate_of_Occurrence: int = Field(alias="Annual Rate of Occurrence (ARO)")
    Unit_Per_Frequency: str = Field(alias="Unit Per Frequency (UF)")
    Total_Unit_Per_Frequency: float = Field(alias="Total Unit Per Frequency (UF Total)")
    Annualized_Loss_Expectancy: float = Field(alias="Annualized Loss Expectancy (ALE)")

class InformationSecurityCostBenefitAnalysis(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    Total_Single_Loss_Expectancy: float = Field(alias="Total Single Loss Expectancy (SLE)")
    Insurance_Contribution: float = Field(alias="Insurance Contribution")
    Deductible: float = Field(alias="Deductible")
    Mitigation_Budget: float = Field(alias="Mitigation Budget")
    Control_Gap: float = Field(alias="Control Gap")
    Annual_Cost_of_Safeguard: str = Field(alias="Annual Cost of Safeguard (ACS)")
    Annualized_Loss_Expectancy_After_Safeguard: float = Field(alias="Annualized Loss Expectancy (ALE) After Safeguard")
    Value_of_Safeguard: float = Field(alias="Value of Safeguard")
    Safeguard_Total: float = Field(alias="Safeguard Total")

class Qualitative(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    Threat: str = Field(alias="Threat")
    Vulnerability: str = Field(alias="Vulnerability")
    Impact: int = Field(alias="Impact(1-5)")
    Likelihood: int = Field(alias="Likelihood(1-5)")
    Controllability: int = Field(alias="Controllability(1-5)")
    Risk: str = Field(alias="Risk")

class ReportData(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    Company_Info: CompanyInfo = Field(alias="Company Info")
    Company_Qualitative_Risk_Criteria_Acceptance: CompanyQualitativeRiskCriteriaAcceptance = Field(
        alias="Company Qualitative Risk Criteria Acceptance"
    )
    Company_Quantitative_Risk_Criteria: CompanyQuantitativeRiskCriteria = Field(
        alias="Company Quantitative Risk Criteria (Business Impact)"
    )
    Quantitative: list[Quantitative]
    Information_Security_Cost_Benefit_Analysis: list[InformationSecurityCostBenefitAnalysis] = Field(
        alias="Information Security Cost Benefit Analysis"
    )
    Qualitative: list[Qualitative]


# --- Dynamic Helper Functions ---
def parse_currency_value(value_str: str) -> float:
    """Parse currency string to float (e.g., '€ 800.000,00' -> 800000.0)"""
    try:
        cleaned = re.sub(r'[€$£\s]', '', value_str)
        cleaned = cleaned.replace('.', '').replace(',', '.')
        return float(cleaned)
    except:
        return 0.0

def parse_percentage_range(range_str: str) -> tuple[float, float]:
    """Parse percentage range (e.g., '0% - 2%' -> (0.0, 2.0))"""
    try:
        parts = re.findall(r'\d+\.?\d*', range_str)
        if len(parts) >= 2:
            return (float(parts[0]), float(parts[1]))
        elif len(parts) == 1:
            return (float(parts[0]), float('inf'))
        return (0.0, 0.0)
    except:
        return (0.0, 0.0)

def parse_currency_range(range_str: str) -> tuple[float, float]:
    """Parse currency range (e.g., '€1 - €5 Million' -> (1000000, 5000000))"""
    try:
        parts = re.findall(r'\d+\.?\d*', range_str)
        multiplier = 1
        
        if 'million' in range_str.lower():
            multiplier = 1_000_000
        elif 'billion' in range_str.lower():
            multiplier = 1_000_000_000
        elif 'thousand' in range_str.lower() or 'k' in range_str.lower():
            multiplier = 1_000
        
        if len(parts) >= 2:
            return (float(parts[0]) * multiplier, float(parts[1]) * multiplier)
        elif len(parts) == 1:
            if '+' in range_str:
                return (float(parts[0]) * multiplier, float('inf'))
            else:
                return (0, float(parts[0]) * multiplier)
        return (0.0, 0.0)
    except:
        return (0.0, 0.0)

def get_quantitative_risk_level(ale: float, criteria: CompanyQuantitativeRiskCriteria) -> str:
    """Dynamically determine risk level based on company's criteria"""
    sorted_criteria = []
    for range_str, level in criteria.criteria.items():
        lower, upper = parse_currency_range(range_str)
        sorted_criteria.append((lower, upper, level))
    
    sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
    for lower, upper, level in sorted_criteria:
        if ale >= lower:
            return level
    
    return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

def get_qualitative_status(risk_pct: float, criteria: CompanyQualitativeRiskCriteriaAcceptance) -> str:
    """Dynamically determine qualitative risk status based on company's criteria"""
    sorted_criteria = []
    for range_str, status in criteria.criteria.items():
        lower, upper = parse_percentage_range(range_str)
        sorted_criteria.append((lower, upper, status))
    
    sorted_criteria.sort(key=lambda x: x[0])
    
    for lower, upper, status in sorted_criteria:
        if lower <= risk_pct < upper:
            return status
    
    return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

def get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
    """Calculate qualitative risk percentage"""
    raw_score = impact * likelihood * (6 - controllability)
    return min(100.0, (raw_score / 125.0) * 100)

def build_criteria_description(criteria_dict: dict[str, str], is_quantitative: bool = True) -> str:
    """Build human-readable criteria description for AI prompts"""
    if not criteria_dict:
        return "No criteria defined"
    
    try:
        if is_quantitative:
            items = [f"{range_str} = {level}" for range_str, level in criteria_dict.items()]
        else:
            items = [f"{range_str} = {status}" for range_str, status in criteria_dict.items()]
        return ", ".join(items)
    except Exception as e:
        return "Error building criteria"

# --- DOCX Helper Functions with Times New Roman ---
def set_times_new_roman(paragraph, size=11):
    """Set font to Times New Roman for all runs in paragraph"""
    for run in paragraph.runs:
        run.font.name = 'Times New Roman'
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(0, 0, 0)
        # Ensure font is applied to complex scripts too
        r = run._element
        rPr = r.get_or_add_rPr()
        rFonts = OxmlElement('w:rFonts')
        rFonts.set(qn('w:ascii'), 'Times New Roman')
        rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        rFonts.set(qn('w:cs'), 'Times New Roman')
        rPr.insert(0, rFonts)

def add_heading(doc, text, level):
    """Add heading with Times New Roman"""
    heading = doc.add_heading(level=level)
    run = heading.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(0, 0, 0)
    if level == 0:
        run.font.size = Pt(16)
        run.bold = True
        heading.paragraph_format.space_after = Pt(12)
    elif level == 1:
        run.font.size = Pt(14)
        run.bold = True
        heading.paragraph_format.space_before = Pt(12)
        heading.paragraph_format.space_after = Pt(6)
    else:
        run.font.size = Pt(12)
        run.bold = True
        heading.paragraph_format.space_before = Pt(10)
        heading.paragraph_format.space_after = Pt(4)
    heading.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    heading.paragraph_format.line_spacing = 1.0

def add_paragraph(doc, text, bold=False, size=11):
    """Add paragraph with Times New Roman"""
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    if bold:
        run.bold = True
    # Set line spacing to single
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(6)
    return p

def add_bullet_point(doc, text, size=11):
    """Add bullet point with Times New Roman"""
    p = doc.add_paragraph(style='List Bullet')
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor(0, 0, 0)
    # Set line spacing to single
    p.paragraph_format.line_spacing = 1.0
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    return p

def add_table(doc, headers, data):
    """Add table with Times New Roman formatting"""
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'
    
    # Header row
    hdr_cells = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        hdr_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in hdr_cells[i].paragraphs[0].runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(11)
            run.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)
    
    # Data rows
    for row in data:
        row_cells = table.add_row().cells
        for i, cell in enumerate(row):
            row_cells[i].text = str(cell)
            row_cells[i].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in row_cells[i].paragraphs[0].runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                run.font.color.rgb = RGBColor(0, 0, 0)
    
    return table

def add_spacing(doc, lines=1):
    """Add spacing between elements"""
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6 * lines)
    p.paragraph_format.line_spacing = 1.0

LOGO_PATH = Path(__file__).parent / "assets" / "logo.png"

def add_logo_if_exists(doc):
    if LOGO_PATH.exists():
        paragraph = doc.add_paragraph()
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run()
        run.add_picture(str(LOGO_PATH), width=Inches(2.0))
        add_spacing(doc, 1)

# --- AI Narrative Generators ---
def _call_openai(prompt: str) -> dict:
    """Call OpenAI API and return JSON response"""
    try:
        response = client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=2000,
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        content = response.choices[0].message.content.strip()
        result = json.loads(content)
        
        # Ensure all values are strings
        for key, value in result.items():
            if not isinstance(value, str):
                result[key] = str(value) if value is not None else ""
        
        return result
    except Exception as e:
        raise RuntimeError(f"OpenAI API error: {e}")

def generate_ai_for_technical_report(report_data: ReportData) -> dict:
    """Generate AI content for technical report"""
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    asset_name = report_data.Company_Info.Assetname or "enterprise"
    
    qual_context = []
    for qual in report_data.Qualitative:
        calc_pct = get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
        provided_pct = float(qual.Risk.rstrip('%'))
        status = get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
        qual_context.append({
            "Threat": qual.Threat,
            "Vulnerability": qual.Vulnerability,
            "Impact": qual.Impact,
            "Likelihood": qual.Likelihood,
            "Controllability": qual.Controllability,
            "Calculated_Risk_Pct": round(calc_pct, 1),
            "Provided_Risk_Pct": round(provided_pct, 1),
            "Status": status
        })

    quant_context = []
    for q in report_data.Quantitative:
        risk_level = get_quantitative_risk_level(q.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
        quant_context.append({
            "Threat_Agent": q.Threat_Agent,
            "Exposure_Factor_Pct": q.Exposure_Factor,
            "SLE": q.Single_Loss_Expectancy,
            "ARO": q.Annual_Rate_of_Occurrence,
            "UF": q.Unit_Per_Frequency,
            "UF_Total": q.Total_Unit_Per_Frequency,
            "ALE": q.Annualized_Loss_Expectancy,
            "Risk_Level": risk_level
        })

    quant_criteria_desc = build_criteria_description(report_data.Company_Quantitative_Risk_Criteria.criteria, is_quantitative=True)
    qual_criteria_desc = build_criteria_description(report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria, is_quantitative=False)

    prompt = f"""
You are a senior risk engineer. Generate professional analysis content for a technical risk assessment report.

COMPANY CONTEXT:
- Company ID: {report_data.Company_Info.Company_ID}
- Asset Value: {report_data.Company_Info.Asset_Value}
- Asset Type: {asset_name}

RISK CRITERIA:
- Quantitative: {quant_criteria_desc}
- Qualitative: {qual_criteria_desc}

FINANCIAL DATA:
- Total ALE Before: €{total_ale:,.2f}
- ALE After Safeguard: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}
- Mitigation Budget: €{cb.Mitigation_Budget:,.2f}
- Value of Safeguard: €{cb.Value_of_Safeguard:,.2f}

THREATS:
{json.dumps(quant_context, indent=2)}

QUALITATIVE RISKS:
{json.dumps(qual_context, indent=2)}

Generate JSON with bullet-pointed interpretations:
{{
  "likelihood_interpretation": "string with bullet points starting with •",
  "sle_interpretation": "string with bullet points starting with •",
  "mitigation_interpretation": "string with bullet points starting with •",
  "qualitative_interpretation": "string with bullet points starting with •",
  "five_year_projection": "string with bullet points starting with •",
  "key_recommendations": "string with 3-5 bullet points starting with •, each addressing specific threats by name and their risk levels with actionable steps",
  "risk_acceptance_statement": "2-3 sentences explaining which specific threats exceed acceptable thresholds and why mitigation is critical based on company criteria"
}}

REQUIREMENTS:
- Each field should contain 2-4 bullet points starting with • (except key_recommendations: 3-5 points)
- Each bullet should be a complete sentence with specific data
- Reference actual threat names and amounts from the data
- Be concise but analytical
- Focus on business impact and risk levels according to company criteria
- key_recommendations should be specific to the identified threats, not generic advice
- risk_acceptance_statement should reference specific risk levels and acceptance criteria
"""
    return _call_openai(prompt)

def generate_ai_for_professional_report(report_data: ReportData) -> dict:
    """Generate AI content for professional report"""
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    asset_name = report_data.Company_Info.Assetname or "the client"

    threat_details = []
    for q in report_data.Quantitative:
        risk_level = get_quantitative_risk_level(q.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
        threat_details.append({
            "Threat": q.Threat_Agent,
            "EF": q.Exposure_Factor,
            "SLE": q.Single_Loss_Expectancy,
            "ARO": q.Annual_Rate_of_Occurrence,
            "ALE": q.Annualized_Loss_Expectancy,
            "Risk_Level": risk_level
        })
    
    # Gather vulnerability context for compensatory controls
    qual_vulnerabilities = []
    for qual in report_data.Qualitative:
        qual_vulnerabilities.append({
            "Threat": qual.Threat,
            "Vulnerability": qual.Vulnerability
        })

    prompt = f"""
Generate professional risk analysis content.

COMPANY: {asset_name}
ASSET VALUE: {report_data.Company_Info.Asset_Value}
TOTAL ALE: €{total_ale:,.2f}
ALE AFTER SAFEGUARD: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}
MITIGATION BUDGET: €{cb.Mitigation_Budget:,.2f}
ROI: {cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0:.2f}x

THREATS:
{json.dumps(threat_details, indent=2)}

VULNERABILITIES:
{json.dumps(qual_vulnerabilities, indent=2)}

Generate JSON:
{{
  "executive_summary": "2-3 sentence overview of risk posture",
  "quantitative_insights": "string with bullet points starting with • analyzing each threat",
  "mitigation_justification": "string with bullet points starting with • explaining ROI and safeguard value",
  "recommendations": "string with bullet points starting with • providing 3-5 specific actions",
  "compensatory_controls": "2-3 sentences describing specific compensatory controls or work-arounds that address the identified threats (e.g., for Insider Threat: access monitoring; for Ransomware: backup protocols; for Data Breach: encryption and DLP)"
}}

Keep it professional, data-driven, and actionable. Compensatory controls should be specific to the threats identified.
"""
    return _call_openai(prompt)

def generate_ai_for_executive_report(report_data: ReportData) -> dict:
    """Generate AI content for executive report"""
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    asset_name = report_data.Company_Info.Assetname or "the organization"

    top_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)[:3]
    top_threats_detail = []
    for t in top_threats:
        risk_level = get_quantitative_risk_level(t.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
        top_threats_detail.append(f"{t.Threat_Agent} (ALE: €{t.Annualized_Loss_Expectancy:,.0f}, Risk: {risk_level})")

    prompt = f"""
Generate executive-level risk report content for {asset_name}.

KEY METRICS:
- Total ALE: €{total_ale:,.2f}
- ALE After Safeguard: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}
- Mitigation Budget: €{cb.Mitigation_Budget:,.2f}
- Annual Savings: €{cb.Value_of_Safeguard:,.2f}

TOP THREATS:
{chr(10).join(top_threats_detail)}

Generate JSON:
{{
  "executive_summary": "2-3 sentence high-level overview",
  "key_findings": "string with bullet points starting with • highlighting top 3 threats",
  "financial_impact": "2-3 sentences explaining cost vs benefit",
  "key_recommendations": "string with bullet points starting with • providing 3-5 strategic actions"
}}

Tone: Executive-level, concise, strategic. Focus on business impact and ROI.
"""
    return _call_openai(prompt)


# --- Report Generators (DOCX) ---
def create_report_one(report_data: ReportData, output_path: Path, ai_text: dict):
    """Technical Risk Assessment Report"""
    doc = Document()
    add_logo_if_exists(doc)
    
    # Title
    title = doc.add_heading(level=0)
    title_run = title.add_run("Technical Risk Assessment Report")
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(16)
    title_run.bold = True
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    title.paragraph_format.space_after = Pt(12)
    add_spacing(doc, 1)

    # 1. Company Overview
    add_heading(doc, "1. Company Overview", 1)
    add_bullet_point(doc, f"Company Name: {report_data.Company_Info.Company_ID}")
    add_bullet_point(doc, f"Asset Value: {report_data.Company_Info.Asset_Value}")
    add_bullet_point(doc, f"Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}")
    
    add_paragraph(doc, "This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.")
    add_spacing(doc, 1)

    # 2. Quantitative Risk Assessment
    add_heading(doc, "2. Quantitative Risk Assessment", 1)

    # 2.1 Risk Calculations
    add_heading(doc, "2.1 Risk Calculations", 2)
    add_paragraph(doc, "The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:")
    
    add_bullet_point(doc, "Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)")
    add_bullet_point(doc, "Annualized Loss Expectancy (ALE): ALE = SLE × ARO")
    add_spacing(doc, 1)

    q_data = []
    total_ale_before = 0
    for q in report_data.Quantitative:
        sle = q.Single_Loss_Expectancy
        ale = q.Annualized_Loss_Expectancy
        risk_level = get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
        total_ale_before += ale
        q_data.append([
            q.Threat_Agent,
            f"{q.Exposure_Factor}%",
            f"€{sle:,.0f}",
            str(q.Annual_Rate_of_Occurrence),
            f"€{ale:,.0f}",
            risk_level
        ])
    
    add_table(doc, ['Threat Agent', 'EF (%)', 'SLE (€)', 'ARO', 'ALE (€)', 'Risk Level'], q_data)
    add_spacing(doc, 1)
    
    p = add_paragraph(doc, f"Total ALE Before Safeguard: €{total_ale_before:,.0f}", bold=True)
    add_spacing(doc, 1)

    # 2.2 Likelihood
    add_heading(doc, "2.2 Likelihood of Occurrence", 2)
    add_paragraph(doc, "The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.")
    add_spacing(doc, 1)
    
    likelihood_data = []
    for q in report_data.Quantitative:
        likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
        likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    add_table(doc, ['Threat Agent', 'ARO (per year)', 'Likelihood (%)'], likelihood_data)
    add_spacing(doc, 1)
    
    add_paragraph(doc, "Interpretation:", bold=True)
    likelihood_text = ai_text.get("likelihood_interpretation", "")
    for line in likelihood_text.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 1)

    # 2.3 SLE Impact
    add_heading(doc, "2.3 Immediate Cost Impact (SLE)", 2)
    add_paragraph(doc, "The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.")
    add_spacing(doc, 1)
    
    sle_data = [[q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"] for q in report_data.Quantitative]
    add_table(doc, ['Threat Agent', 'SLE (€)'], sle_data)
    add_spacing(doc, 1)
    
    add_paragraph(doc, "Interpretation:", bold=True)
    sle_text = ai_text.get("sle_interpretation", "")
    for line in sle_text.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 1)

    # 2.4 Mitigation Impact
    add_heading(doc, "2.4 Risk Mitigation and Financial Impact", 2)
    add_paragraph(doc, "Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:")
    add_spacing(doc, 1)
    
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    mitigation_data = [
        ["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"],
        ["Deductible", f"€{cb.Deductible:,.0f}"],
        ["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"],
        ["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"],
        ["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"],
        ["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"]
    ]
    add_table(doc, ["Parameter", "Value (€)"], mitigation_data)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Interpretation:", bold=True)
    mitigation_text = ai_text.get("mitigation_interpretation", "")
    for line in mitigation_text.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 3. Qualitative Assessment
    add_heading(doc, "3. Qualitative Risk Assessment", 1)
    add_paragraph(doc, "The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability")
    add_spacing(doc, 2)
    
    qual_data = []
    for qual in report_data.Qualitative:
        calc_pct = get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
        provided_pct = float(qual.Risk.rstrip('%'))
        status = get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
        risk_score = qual.Impact * qual.Likelihood * qual.Controllability
        qual_data.append([
            qual.Threat,
            qual.Vulnerability,
            str(qual.Impact),
            str(qual.Likelihood),
            str(qual.Controllability),
            str(risk_score),
            status
        ])
    add_table(doc, [
        "Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"
    ], qual_data)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Interpretation:", bold=True)
    qual_text = ai_text.get("qualitative_interpretation", "")
    for line in qual_text.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 4. Risk Acceptance Criteria
    add_heading(doc, "4. Risk Acceptance", 1)
    add_spacing(doc, 1)
    
    add_heading(doc, "4.1 Qualitative Risk Acceptance", 2)
    add_paragraph(doc, "The company's qualitative risk acceptance criteria are defined as follows:")
    add_spacing(doc, 1)
    
    qual_criteria_data = []
    for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
        qual_criteria_data.append([range_str, status])
    add_table(doc, ["Risk Percentage", "Acceptance Level"], qual_criteria_data)
    add_spacing(doc, 2)
    
    add_heading(doc, "4.2 Quantitative Business Impact", 2)
    add_paragraph(doc, "The company's quantitative risk criteria based on business impact are:")
    add_spacing(doc, 1)
    
    quant_criteria_data = []
    for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
        quant_criteria_data.append([range_str, level])
    add_table(doc, ["Business Impact (€)", "Risk Level"], quant_criteria_data)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Interpretation:", bold=True)
    add_bullet_point(doc, f"Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)}' risk category.")
    risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
    add_paragraph(doc, risk_acceptance_text)
    add_spacing(doc, 2)

    # 5. Expected Losses Over 5 Years
    add_heading(doc, "5. Expected Losses Over 5-Year Horizon", 1)
    add_paragraph(doc, "The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:")
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Analysis:", bold=True)
    five_year_text = ai_text.get("five_year_projection", "")
    for line in five_year_text.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 6. Summary and Recommendations
    add_heading(doc, "6. Summary and Recommendations", 1)
    add_spacing(doc, 1)
    
    # Highest risks
    sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
    add_paragraph(doc, "Highest Priority Risks:", bold=True)
    for i, threat in enumerate(sorted_threats[:3], 1):
        risk_level = get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
        add_bullet_point(doc, f"{threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}")
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Key Recommendations:", bold=True)
    add_bullet_point(doc, f"Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.")
    
    # Add AI-generated specific recommendations
    key_recs_text = ai_text.get("key_recommendations", "")
    for line in key_recs_text.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)

    doc.save(output_path)

def create_report_two(report_data: ReportData, output_path: Path, ai_text: dict):
    """Professional Analysis Report"""
    doc = Document()
    add_logo_if_exists(doc)
    
    # Title
    title = doc.add_heading(level=0)
    title_run = title.add_run("Professional Analysis Report")
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(16)
    title_run.bold = True
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    add_spacing(doc, 1)

    # 1. Executive Summary
    add_heading(doc, "1. Executive Summary", 1)
    add_paragraph(doc, ai_text.get("executive_summary", ""))
    add_spacing(doc, 2)

    # 2. Risk Findings and Insights
    add_heading(doc, "2. Risk Findings and Insights", 1)
    add_spacing(doc, 1)

    # 2.1 Quantitative Risk Assessment
    add_heading(doc, "2.1 Quantitative Risk Assessment", 2)
    add_paragraph(doc, "The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:")
    add_spacing(doc, 2)
    
    q_data = []
    total_ale = 0
    for q in report_data.Quantitative:
        ale = q.Annualized_Loss_Expectancy
        risk_level = get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
        total_ale += ale
        q_data.append([
            q.Threat_Agent,
            f"{q.Exposure_Factor}%",
            f"€{q.Single_Loss_Expectancy:,.0f}",
            str(q.Annual_Rate_of_Occurrence),
            f"€{ale:,.0f}",
            risk_level
        ])
    add_table(doc, ['Threat Agent', 'EF (%)', 'SLE (€)', 'ARO', 'ALE (€)', 'Risk Level'], q_data)
    add_spacing(doc, 1)
    
    add_paragraph(doc, f"Total ALE Before Safeguard: €{total_ale:,.0f}", bold=True)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Quantitative Analysis:", bold=True)
    quant_insights = ai_text.get("quantitative_insights", "")
    for line in quant_insights.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 2.2 Likelihood Analysis
    add_heading(doc, "2.2 Likelihood of Occurrence", 2)
    add_paragraph(doc, "The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:")
    add_spacing(doc, 2)
    
    likelihood_data = []
    for q in report_data.Quantitative:
        likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
        likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    add_table(doc, ['Threat Agent', 'ARO (per year)', 'Likelihood (%)'], likelihood_data)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Interpretation:", bold=True)
    for q in report_data.Quantitative:
        likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
        add_bullet_point(doc, f"The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.")
    add_spacing(doc, 2)

    # 2.3 Risk Mitigation and Financial Impact
    add_heading(doc, "2.3 Risk Mitigation and Financial Impact", 2)
    add_paragraph(doc, "The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:")
    add_spacing(doc, 2)
    
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    mitigation_data = [
        ["ALE Before Safeguard", f"€{total_ale:,.0f}"],
        ["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"],
        ["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"],
        ["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"],
        ["ROI", f"{cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0:.2f}x"]
    ]
    add_table(doc, ["Metric", "Value (€)"], mitigation_data)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Financial Justification:", bold=True)
    mitigation_just = ai_text.get("mitigation_justification", "")
    for line in mitigation_just.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 3. Recommendations
    add_heading(doc, "3. Recommendations", 1)
    add_paragraph(doc, "Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:")
    add_spacing(doc, 2)
    
    recs = ai_text.get("recommendations", "")
    for line in recs.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 4. Conclusion
    add_heading(doc, "4. Conclusion", 1)
    add_paragraph(doc, f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.")

    doc.save(output_path)

def create_report_three(report_data: ReportData, output_path: Path, ai_text: dict):
    """Executive Report"""
    doc = Document()
    add_logo_if_exists(doc)
    
    # Title
    title = doc.add_heading(level=0)
    title_run = title.add_run("Executive Report")
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(16)
    title_run.bold = True
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    add_spacing(doc, 1)

    # 1. Executive Summary
    add_heading(doc, "1. Executive Summary", 1)
    add_paragraph(doc, ai_text.get("executive_summary", ""))
    add_spacing(doc, 2)

    # 2. Key Findings
    add_heading(doc, "2. Key Findings", 1)
    add_paragraph(doc, "The following table summarizes the most critical risks facing the organization:")
    add_spacing(doc, 2)
    
    findings_data = []
    for q in report_data.Quantitative:
        risk_level = get_quantitative_risk_level(
            q.Annualized_Loss_Expectancy,
            report_data.Company_Quantitative_Risk_Criteria
        )
        findings_data.append([
            q.Threat_Agent,
            f"€{q.Single_Loss_Expectancy:,.0f}",
            f"€{q.Annualized_Loss_Expectancy:,.0f}",
            risk_level
        ])
    add_table(doc, ["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"], findings_data)
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Key Risk Insights:", bold=True)
    key_findings = ai_text.get("key_findings", "")
    for line in key_findings.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 3. Financial Impact
    add_heading(doc, "3. Financial Impact", 1)
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
    add_paragraph(doc, ai_text.get("financial_impact", ""))
    add_spacing(doc, 2)
    
    add_paragraph(doc, "Financial Summary:", bold=True)
    add_bullet_point(doc, f"Current Annual Risk Exposure: €{total_ale:,.0f}")
    add_bullet_point(doc, f"Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}")
    add_bullet_point(doc, f"Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}")
    add_bullet_point(doc, f"Annual Savings: €{cb.Value_of_Safeguard:,.2f}")
    add_bullet_point(doc, f"Return on Investment: {cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0:.2f}x")
    add_spacing(doc, 2)

    # 4. Key Recommendations
    add_heading(doc, "4. Key Recommendations", 1)
    add_paragraph(doc, "The following strategic actions are recommended for Board approval:")
    add_spacing(doc, 2)
    
    recs = ai_text.get("key_recommendations", "")
    for line in recs.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    add_spacing(doc, 2)

    # 5. Conclusion
    add_heading(doc, "5. Conclusion", 1)
    add_paragraph(doc, f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.")

    doc.save(output_path)

def create_report_four(report_data: ReportData, output_path: Path, ai_text: dict):
    """Risk Acceptance Form - Professional Layout"""
    doc = Document()
    section = doc.sections[0]
    section.orientation = WD_ORIENT.LANDSCAPE
    section.page_width = Inches(11)
    section.page_height = Inches(8.5)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)

    add_logo_if_exists(doc)
    
    # Title with underline
    title = doc.add_heading(level=0)
    title_run = title.add_run("Risk Acceptance Form")
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(18)
    title_run.bold = True
    title_run.underline = True
    title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    add_spacing(doc, 1)
    
    # Header Information Table
    header_table = doc.add_table(rows=4, cols=2)
    header_table.style = 'Table Grid'
    header_cells = [
        (0, 0, "Company Name:", report_data.Company_Info.Company_ID.strip('{}')),
        (1, 0, "Date Generated:", datetime.now().strftime('%d/%m/%Y')),
        (2, 0, "Asset/Service/Location Name:", report_data.Company_Info.Assetname or "N/A"),
        (3, 0, "Generated By:", "CETBIX SECURITY SYSTEM")
    ]
    
    for row, col, label, value in header_cells:
        cell_label = header_table.rows[row].cells[0]
        cell_value = header_table.rows[row].cells[1]
        cell_label.text = label
        cell_value.text = value
        
        # Format label cell
        for paragraph in cell_label.paragraphs:
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                run.bold = True
        
        # Format value cell
        for paragraph in cell_value.paragraphs:
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
        
        # No shading - keep it clean with only black borders
        pass
    
    add_spacing(doc, 2)

    # Risk Details Section
    add_heading(doc, "Risk Details", 2)
    threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    
    risk_table = doc.add_table(rows=4, cols=2)
    risk_table.style = 'Table Grid'
    
    risk_data = [
        ("Identified Risk(s):", threats),
        ("Observation:", f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties."),
        ("Annual Financial Impact:", f"€{total_ale:,.2f}"),
        ("Duration of Acceptance:", "12 months from date of signature, unless renewed.")
    ]
    
    for i, (label, value) in enumerate(risk_data):
        risk_table.rows[i].cells[0].text = label
        risk_table.rows[i].cells[1].text = value
        
        # Format cells
        for cell in risk_table.rows[i].cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
        
        # Bold label column
        for run in risk_table.rows[i].cells[0].paragraphs[0].runs:
            run.bold = True
        
        # No shading - keep it clean with only black borders
        pass
    
    # Set column widths
    risk_table.columns[0].width = Inches(2.5)
    risk_table.columns[1].width = Inches(6.5)
    
    add_spacing(doc, 2)

    # Mitigation Section
    add_heading(doc, "Mitigation Strategy", 2)
    add_paragraph(doc, "Recommended Mitigation Actions:", bold=True, size=11)
    recs = ai_text.get("recommendations", "")
    for line in recs.split("•"):
        line = line.strip()
        if line:
            add_bullet_point(doc, line)
    
    add_spacing(doc, 1)
    add_paragraph(doc, "Compensatory Controls / Work Around:", bold=True, size=11)
    compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
    add_paragraph(doc, compensatory_text)
    add_spacing(doc, 2)

    # CISO & CIO Recommendation Section
    add_heading(doc, "CISO & CIO Recommendation", 2)
    add_paragraph(doc, "Please select the recommended action:")
    
    # Checkbox options
    checkbox_p = doc.add_paragraph()
    checkbox_run = checkbox_p.add_run("☐ Create New Control(s)     ☐ Avoid Risk     ☐ Fix Current Control(s)     ☐ Accept Risk     ☐ Transfer Risk")
    checkbox_run.font.name = 'Times New Roman'
    checkbox_run.font.size = Pt(11)
    
    add_paragraph(doc, "If transferring risk, enter the party name: _________________________________________________")
    add_spacing(doc, 1)
    
    # CISO/CIO Signature Table
    ciso_table = doc.add_table(rows=3, cols=4)
    ciso_table.style = 'Table Grid'
    
    ciso_table.rows[0].cells[0].text = "Role"
    ciso_table.rows[0].cells[1].text = "Name"
    ciso_table.rows[0].cells[2].text = "Signature"
    ciso_table.rows[0].cells[3].text = "Date"
    
    ciso_table.rows[1].cells[0].text = "CISO"
    ciso_table.rows[2].cells[0].text = "CIO"
    
    # Format header row
    for cell in ciso_table.rows[0].cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                run.bold = True
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # No shading - keep it clean with only black borders
    
    # Format data rows
    for i in [1, 2]:
        for cell in ciso_table.rows[i].cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
            # Add height for signatures
            cell._element.get_or_add_tcPr().append(OxmlElement('w:tcW'))
    
    # Set column widths
    ciso_table.columns[0].width = Inches(1.2)
    ciso_table.columns[1].width = Inches(2.5)
    ciso_table.columns[2].width = Inches(2.5)
    ciso_table.columns[3].width = Inches(1.5)
    
    add_spacing(doc, 2)

    # Management Approval Section
    add_heading(doc, "Management Review & Approval", 2)
    add_paragraph(doc, "Please provide your feedback on the following questions:", bold=True, size=11)
    add_spacing(doc, 1)
    
    # Questions table
    questions_table = doc.add_table(rows=4, cols=2)
    questions_table.style = 'Table Grid'
    
    questions_data = [
        ("Question", "Response"),
        ("Do you agree with the identified risk?\nIf NO, please explain:", ""),
        ("Do you agree with the recommendations?\nIf NO, please explain:", ""),
        ("Alternative mitigation options\n(if any):", "")
    ]
    
    for i, (question, response) in enumerate(questions_data):
        questions_table.rows[i].cells[0].text = question
        questions_table.rows[i].cells[1].text = response
        
        # Format cells
        for paragraph in questions_table.rows[i].cells[0].paragraphs:
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
                if i == 0:
                    run.bold = True
        
        # Header row formatting
        if i == 0:
            for cell in questions_table.rows[i].cells:
                paragraph = cell.paragraphs[0]
                paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
                # No shading - keep it clean with only black borders
    
    # Set column widths
    questions_table.columns[0].width = Inches(3.5)
    questions_table.columns[1].width = Inches(5.5)
    
    add_spacing(doc, 2)

    # Final Acknowledgement
    acknowledgement_p = doc.add_paragraph()
    ack_run = acknowledgement_p.add_run("ACKNOWLEDGEMENT: Signing below constitutes acknowledgement and acceptance of the risk outlined above. Please stamp this document to seal acceptance.")
    ack_run.font.name = 'Times New Roman'
    ack_run.font.size = Pt(11)
    ack_run.bold = True
    acknowledgement_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_spacing(doc, 1)
    
    # Signature Table
    sig_table = doc.add_table(rows=4, cols=4)
    sig_table.style = 'Table Grid'
    
    sig_table.rows[0].cells[0].text = "Role"
    sig_table.rows[0].cells[1].text = "Name"
    sig_table.rows[0].cells[2].text = "Signature"
    sig_table.rows[0].cells[3].text = "Date"
    
    sig_table.rows[1].cells[0].text = "Data Owner"
    sig_table.rows[2].cells[0].text = "Risk Owner"
    sig_table.rows[3].cells[0].text = "Management"
    
    # Format header row
    for cell in sig_table.rows[0].cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)
                run.bold = True
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # No shading - keep it clean with only black borders
    
    # Format data rows
    for i in [1, 2, 3]:
        for cell in sig_table.rows[i].cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
    
    # Set column widths
    sig_table.columns[0].width = Inches(1.2)
    sig_table.columns[1].width = Inches(2.5)
    sig_table.columns[2].width = Inches(2.5)
    sig_table.columns[3].width = Inches(1.5)

    doc.save(output_path)


# --- Report Generation ---
def generate_reports(report_data: ReportData):
    """Generate all reports with AI-generated content and return as base64-encoded files."""
    clean_id = report_data.Company_Info.Company_ID.strip("{}")
    company_dir = Path(REPORTS_DIR) / clean_id
    company_dir.mkdir(parents=True, exist_ok=True)

    # Generate specialized AI narratives with FULL data context
    ai_technical = generate_ai_for_technical_report(report_data)
    ai_professional = generate_ai_for_professional_report(report_data)
    ai_executive = generate_ai_for_executive_report(report_data)

    # DOCX paths
  
    docx1 = company_dir / "Technical_Risk_Assessment.docx"
    docx2 = company_dir / "Professional_Analysis.docx"
    docx3 = company_dir / "Executive_Report.docx"
    docx4 = company_dir / "Risk_Acceptance_Form.docx"

    # Generate DOCX
    create_report_one(report_data, docx1, ai_technical)
    create_report_two(report_data, docx2, ai_professional)
    create_report_three(report_data, docx3, ai_executive)
    create_report_four(report_data, docx4, ai_professional)

    # PDF paths
   
    pdf1 = company_dir / "Technical_Risk_Assessment.pdf"
    pdf2 = company_dir / "Professional_Analysis.pdf"
    pdf3 = company_dir / "Executive_Report.pdf"
    pdf4 = company_dir / "Risk_Acceptance_Form.pdf"

    # Generate PDF
    create_report_one_pdf(report_data, str(pdf1), ai_technical)
    create_report_two_pdf(report_data, str(pdf2), ai_professional)
    create_report_three_pdf(report_data, str(pdf3), ai_executive)
    create_report_four_pdf(report_data, str(pdf4), ai_professional)

    # Read and encode files as base64
    def encode_file_to_base64(file_path):
        """Read a file and encode it to base64 string."""
        with open(file_path, 'rb') as f:
            return base64.b64encode(f.read()).decode('utf-8')
    
   

    return {
        "Technical_Risk_Assessment_docx": encode_file_to_base64(docx1),
        "Professional_Analysis_docx": encode_file_to_base64(docx2),
        "Executive_Report_docx": encode_file_to_base64(docx3),
        "Risk_Acceptance_Form_docx": encode_file_to_base64(docx4),
        "Technical_Risk_Assessment_pdf": encode_file_to_base64(pdf1),
        "Professional_Analysis_pdf": encode_file_to_base64(pdf2),
        "Executive_Report_pdf": encode_file_to_base64(pdf3),
        "Risk_Acceptance_Form_pdf": encode_file_to_base64(pdf4),
    }

# --- FastAPI Endpoint ---
@app.post("/generate_reports/")
async def generate_reports_endpoint(request: Request):
    try:
        data = await request.json()
        report_data = ReportData(**data)
        result = generate_reports(report_data)
        return JSONResponse(content=result)
    except Exception as e:
        import traceback
        error_details = traceback.format_exc()
        print("ERROR TRACEBACK:")
        print(error_details)
        raise HTTPException(status_code=500, detail=f"Report generation failed: {str(e)}")