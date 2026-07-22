# # # # # # Working code but have few hardcoded things
# # # # # from reportlab.lib import colors
# # # # # from reportlab.lib.pagesizes import letter, landscape, A4
# # # # # from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # # # # from reportlab.lib.units import inch
# # # # # from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
# # # # # from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
# # # # # from reportlab.pdfbase import pdfmetrics
# # # # # from reportlab.pdfbase.ttfonts import TTFont
# # # # # from datetime import datetime
# # # # # import re

# # # # # # Register Times New Roman (using reportlab's built-in Times-Roman)
# # # # # # Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic are available by default

# # # # # # --- Helper Functions ---
# # # # # def _ensure_string(value) -> str:
# # # # #     """Convert any AI response value to a clean string."""
# # # # #     if isinstance(value, str):
# # # # #         return value
# # # # #     elif isinstance(value, (list, tuple)):
# # # # #         return "• " + "\n• ".join(str(item).strip() for item in value if str(item).strip())
# # # # #     elif isinstance(value, dict):
# # # # #         return str(value)
# # # # #     else:
# # # # #         return str(value)

# # # # # def _split_bullets(text: str):
# # # # #     """Split a string by '•' and clean items."""
# # # # #     if not text:
# # # # #         return []
# # # # #     parts = text.split("•")
# # # # #     items = []
# # # # #     for part in parts:
# # # # #         cleaned = part.strip()
# # # # #         if cleaned:
# # # # #             items.append(cleaned)
# # # # #     return items

# # # # # def parse_currency_range(range_str: str) -> tuple[float, float]:
# # # # #     """Parse currency range"""
# # # # #     try:
# # # # #         parts = re.findall(r'\d+\.?\d*', range_str)
# # # # #         multiplier = 1
        
# # # # #         if 'million' in range_str.lower():
# # # # #             multiplier = 1_000_000
# # # # #         elif 'billion' in range_str.lower():
# # # # #             multiplier = 1_000_000_000
# # # # #         elif 'thousand' in range_str.lower() or 'k' in range_str.lower():
# # # # #             multiplier = 1_000
        
# # # # #         if len(parts) >= 2:
# # # # #             return (float(parts[0]) * multiplier, float(parts[1]) * multiplier)
# # # # #         elif len(parts) == 1:
# # # # #             if '+' in range_str:
# # # # #                 return (float(parts[0]) * multiplier, float('inf'))
# # # # #             else:
# # # # #                 return (0, float(parts[0]) * multiplier)
# # # # #         return (0.0, 0.0)
# # # # #     except:
# # # # #         return (0.0, 0.0)

# # # # # def parse_percentage_range(range_str: str) -> tuple[float, float]:
# # # # #     """Parse percentage range"""
# # # # #     try:
# # # # #         parts = re.findall(r'\d+\.?\d*', range_str)
# # # # #         if len(parts) >= 2:
# # # # #             return (float(parts[0]), float(parts[1]))
# # # # #         elif len(parts) == 1:
# # # # #             return (float(parts[0]), float('inf'))
# # # # #         return (0.0, 0.0)
# # # # #     except:
# # # # #         return (0.0, 0.0)

# # # # # def _get_quantitative_risk_level(ale: float, criteria) -> str:
# # # # #     """Dynamically determine risk level"""
# # # # #     sorted_criteria = []
# # # # #     for range_str, level in criteria.criteria.items():
# # # # #         lower, upper = parse_currency_range(range_str)
# # # # #         sorted_criteria.append((lower, upper, level))
    
# # # # #     sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
# # # # #     for lower, upper, level in sorted_criteria:
# # # # #         if ale >= lower:
# # # # #             return level
    
# # # # #     return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

# # # # # def _get_qualitative_status(risk_pct: float, criteria) -> str:
# # # # #     """Dynamically determine qualitative risk status"""
# # # # #     sorted_criteria = []
# # # # #     for range_str, status in criteria.criteria.items():
# # # # #         lower, upper = parse_percentage_range(range_str)
# # # # #         sorted_criteria.append((lower, upper, status))
    
# # # # #     sorted_criteria.sort(key=lambda x: x[0])
    
# # # # #     for lower, upper, status in sorted_criteria:
# # # # #         if lower <= risk_pct < upper:
# # # # #             return status
    
# # # # #     return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

# # # # # def _get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
# # # # #     """Calculate qualitative risk percentage"""
# # # # #     raw = impact * likelihood * (6 - controllability)
# # # # #     return min(100.0, (raw / 125.0) * 100)

# # # # # # --- Custom Styles with Times New Roman ---
# # # # # def get_custom_styles():
# # # # #     """Get custom styles with Times-Roman font"""
# # # # #     styles = getSampleStyleSheet()
    
# # # # #     # Title style
# # # # #     styles.add(ParagraphStyle(
# # # # #         name='CustomTitle',
# # # # #         parent=styles['Heading1'],
# # # # #         fontName='Times-Bold',
# # # # #         fontSize=16,
# # # # #         textColor=colors.black,
# # # # #         spaceAfter=12,
# # # # #         alignment=TA_CENTER
# # # # #     ))
    
# # # # #     # Heading 1
# # # # #     styles.add(ParagraphStyle(
# # # # #         name='CustomHeading1',
# # # # #         parent=styles['Heading1'],
# # # # #         fontName='Times-Bold',
# # # # #         fontSize=14,
# # # # #         textColor=colors.black,
# # # # #         spaceAfter=6,
# # # # #         spaceBefore=12,
# # # # #         alignment=TA_LEFT
# # # # #     ))
    
# # # # #     # Heading 2
# # # # #     styles.add(ParagraphStyle(
# # # # #         name='CustomHeading2',
# # # # #         parent=styles['Heading2'],
# # # # #         fontName='Times-Bold',
# # # # #         fontSize=12,
# # # # #         textColor=colors.black,
# # # # #         spaceAfter=4,
# # # # #         spaceBefore=10,
# # # # #         alignment=TA_LEFT
# # # # #     ))
    
# # # # #     # Normal body text
# # # # #     styles.add(ParagraphStyle(
# # # # #         name='CustomBody',
# # # # #         parent=styles['Normal'],
# # # # #         fontName='Times-Roman',
# # # # #         fontSize=11,
# # # # #         textColor=colors.black,
# # # # #         alignment=TA_JUSTIFY,
# # # # #         spaceAfter=6
# # # # #     ))
    
# # # # #     # Bold body text
# # # # #     styles.add(ParagraphStyle(
# # # # #         name='CustomBodyBold',
# # # # #         parent=styles['Normal'],
# # # # #         fontName='Times-Bold',
# # # # #         fontSize=11,
# # # # #         textColor=colors.black,
# # # # #         alignment=TA_LEFT,
# # # # #         spaceAfter=6
# # # # #     ))
    
# # # # #     # Bullet point style
# # # # #     styles.add(ParagraphStyle(
# # # # #         name='CustomBullet',
# # # # #         parent=styles['Normal'],
# # # # #         fontName='Times-Roman',
# # # # #         fontSize=11,
# # # # #         textColor=colors.black,
# # # # #         leftIndent=20,
# # # # #         bulletIndent=10,
# # # # #         spaceAfter=4
# # # # #     ))
    
# # # # #     return styles

# # # # # def create_table_with_style(data, col_widths=None):
# # # # #     """Create a professional table with Times-Roman font"""
# # # # #     table = Table(data, colWidths=col_widths)
# # # # #     table.setStyle(TableStyle([
# # # # #         # Header row
# # # # #         ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
# # # # #         ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
# # # # #         ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
# # # # #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# # # # #         ('FONTSIZE', (0, 0), (-1, 0), 11),
# # # # #         ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
# # # # #         # Body rows
# # # # #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# # # # #         ('FONTSIZE', (0, 1), (-1, -1), 11),
# # # # #         ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
# # # # #         ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
# # # # #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# # # # #         ('TOPPADDING', (0, 1), (-1, -1), 8),
# # # # #         ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
# # # # #     ]))
# # # # #     return table


# # # # # # --- REPORT 1: Technical Risk Assessment ---
# # # # # def create_report_one_pdf(report_data, output_path: str, ai_text: dict):
# # # # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # # #     story = []
# # # # #     styles = get_custom_styles()

# # # # #     # Title
# # # # #     story.append(Paragraph("Technical Risk Assessment Report", styles['CustomTitle']))
# # # # #     story.append(Spacer(1, 0.15*inch))

# # # # #     # 1. Company Overview
# # # # #     story.append(Paragraph("1. Company Overview", styles['CustomHeading1']))
# # # # #     story.append(Paragraph(f"• Company Name: {report_data.Company_Info.Company_ID}", styles['CustomBullet']))
# # # # #     story.append(Paragraph(f"• Asset Value: {report_data.Company_Info.Asset_Value}", styles['CustomBullet']))
# # # # #     story.append(Paragraph(f"• Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}", styles['CustomBullet']))
    
# # # # #     story.append(Paragraph("This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.1*inch))

# # # # #     # 2. Quantitative Risk Assessment
# # # # #     story.append(Paragraph("2. Quantitative Risk Assessment", styles['CustomHeading1']))

# # # # #     # 2.1 Risk Calculations
# # # # #     story.append(Paragraph("2.1 Risk Calculations", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:", styles['CustomBody']))
    
# # # # #     story.append(Paragraph("• Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)", styles['CustomBullet']))
# # # # #     story.append(Paragraph("• Annualized Loss Expectancy (ALE): ALE = SLE × ARO", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.1*inch))

# # # # #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# # # # #     total_ale_before = 0
# # # # #     for q in report_data.Quantitative:
# # # # #         ale = q.Annualized_Loss_Expectancy
# # # # #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# # # # #         total_ale_before += ale
# # # # #         q_data.append([
# # # # #             q.Threat_Agent,
# # # # #             f"{q.Exposure_Factor}%",
# # # # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # # # #             str(q.Annual_Rate_of_Occurrence),
# # # # #             f"€{ale:,.0f}",
# # # # #             risk_level
# # # # #         ])
    
# # # # #     story.append(create_table_with_style(q_data))
# # # # #     story.append(Spacer(1, 0.15*inch))
# # # # #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale_before:,.0f}</b>", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2.2 Likelihood
# # # # #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# # # # #     for q in report_data.Quantitative:
# # # # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # # # #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# # # # #     story.append(create_table_with_style(likelihood_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # # #     likelihood_text = ai_text.get("likelihood_interpretation", "")
# # # # #     for line in _split_bullets(likelihood_text):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2.3 SLE Impact
# # # # #     story.append(Paragraph("2.3 Immediate Cost Impact (SLE)", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     sle_data = [["Threat Agent", "SLE (€)"]]
# # # # #     for q in report_data.Quantitative:
# # # # #         sle_data.append([q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"])
    
# # # # #     story.append(create_table_with_style(sle_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # # #     sle_text = ai_text.get("sle_interpretation", "")
# # # # #     for line in _split_bullets(sle_text):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2.4 Mitigation Impact
# # # # #     story.append(Paragraph("2.4 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# # # # #     mitigation_data = [["Parameter", "Value (€)"]]
# # # # #     mitigation_data.append(["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"])
# # # # #     mitigation_data.append(["Deductible", f"€{cb.Deductible:,.0f}"])
# # # # #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# # # # #     mitigation_data.append(["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"])
# # # # #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# # # # #     mitigation_data.append(["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"])
    
# # # # #     story.append(create_table_with_style(mitigation_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # # #     mitigation_text = ai_text.get("mitigation_interpretation", "")
# # # # #     for line in _split_bullets(mitigation_text):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 3. Qualitative Assessment
# # # # #     story.append(Paragraph("3. Qualitative Risk Assessment", styles['CustomHeading1']))
# # # # #     story.append(Paragraph("The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     qual_data = [["Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"]]
# # # # #     for qual in report_data.Qualitative:
# # # # #         calc_pct = _get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
# # # # #         status = _get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
# # # # #         risk_score = qual.Impact * qual.Likelihood * qual.Controllability
# # # # #         qual_data.append([
# # # # #             qual.Threat,
# # # # #             qual.Vulnerability,
# # # # #             str(qual.Impact),
# # # # #             str(qual.Likelihood),
# # # # #             str(qual.Controllability),
# # # # #             str(risk_score),
# # # # #             status
# # # # #         ])
    
# # # # #     story.append(create_table_with_style(qual_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # # #     qual_text = ai_text.get("qualitative_interpretation", "")
# # # # #     for line in _split_bullets(qual_text):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 4. Risk Acceptance Criteria
# # # # #     story.append(Paragraph("4. Risk Acceptance", styles['CustomHeading1']))
# # # # #     story.append(Spacer(1, 0.1*inch))
    
# # # # #     story.append(Paragraph("4.1 Qualitative Risk Acceptance", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The company's qualitative risk acceptance criteria are defined as follows:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.1*inch))
    
# # # # #     qual_criteria_data = [["Risk Percentage", "Acceptance Level"]]
# # # # #     for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
# # # # #         qual_criteria_data.append([range_str, status])
# # # # #     story.append(create_table_with_style(qual_criteria_data))
# # # # #     story.append(Spacer(1, 0.3*inch))
    
# # # # #     story.append(Paragraph("4.2 Quantitative Business Impact", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The company's quantitative risk criteria based on business impact are:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.1*inch))
    
# # # # #     quant_criteria_data = [["Business Impact (€)", "Risk Level"]]
# # # # #     for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
# # # # #         quant_criteria_data.append([range_str, level])
# # # # #     story.append(create_table_with_style(quant_criteria_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # # #     risk_level = _get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)
# # # # #     story.append(Paragraph(f"• Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{risk_level}' risk category.", styles['CustomBullet']))
# # # # #     story.append(Paragraph("• Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 5. Expected Losses Over 5 Years
# # # # #     story.append(Paragraph("5. Expected Losses Over 5-Year Horizon", styles['CustomHeading1']))
# # # # #     story.append(Paragraph("The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Analysis:</b>", styles['CustomBodyBold']))
# # # # #     five_year_text = ai_text.get("five_year_projection", "")
# # # # #     for line in _split_bullets(five_year_text):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 6. Summary and Recommendations
# # # # #     story.append(Paragraph("6. Summary and Recommendations", styles['CustomHeading1']))
# # # # #     story.append(Spacer(1, 0.1*inch))
    
# # # # #     sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
# # # # #     story.append(Paragraph("<b>Highest Priority Risks:</b>", styles['CustomBodyBold']))
# # # # #     for threat in sorted_threats[:3]:
# # # # #         risk_level = _get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
# # # # #         story.append(Paragraph(f"• {threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Key Recommendations:</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph(f"• Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.", styles['CustomBullet']))
# # # # #     story.append(Paragraph("• Align insurance contributions, deductibles, and mitigation budget to cover potential SLE scenarios.", styles['CustomBullet']))
# # # # #     story.append(Paragraph("• Prioritize controls for threats exceeding the company's acceptable risk thresholds.", styles['CustomBullet']))
# # # # #     story.append(Paragraph("• Establish continuous monitoring and quarterly risk reviews to ensure ongoing compliance with risk appetite.", styles['CustomBullet']))

# # # # #     doc.build(story)


# # # # # # --- REPORT 2: Professional Analysis Report ---
# # # # # def create_report_two_pdf(report_data, output_path: str, ai_text: dict):
# # # # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # # #     story = []
# # # # #     styles = get_custom_styles()

# # # # #     # Title
# # # # #     story.append(Paragraph("Professional Analysis Report", styles['CustomTitle']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 1. Executive Summary
# # # # #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# # # # #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2. Risk Findings and Insights
# # # # #     story.append(Paragraph("2. Risk Findings and Insights", styles['CustomHeading1']))
# # # # #     story.append(Spacer(1, 0.1*inch))

# # # # #     # 2.1 Quantitative Risk Assessment
# # # # #     story.append(Paragraph("2.1 Quantitative Risk Assessment", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# # # # #     total_ale = 0
# # # # #     for q in report_data.Quantitative:
# # # # #         ale = q.Annualized_Loss_Expectancy
# # # # #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# # # # #         total_ale += ale
# # # # #         q_data.append([
# # # # #             q.Threat_Agent,
# # # # #             f"{q.Exposure_Factor}%",
# # # # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # # # #             str(q.Annual_Rate_of_Occurrence),
# # # # #             f"€{ale:,.0f}",
# # # # #             risk_level
# # # # #         ])
    
# # # # #     story.append(create_table_with_style(q_data))
# # # # #     story.append(Spacer(1, 0.15*inch))
# # # # #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale:,.0f}</b>", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Quantitative Analysis:</b>", styles['CustomBodyBold']))
# # # # #     quant_insights = ai_text.get("quantitative_insights", "")
# # # # #     for line in _split_bullets(quant_insights):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2.2 Likelihood Analysis
# # # # #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# # # # #     for q in report_data.Quantitative:
# # # # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # # # #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# # # # #     story.append(create_table_with_style(likelihood_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # # #     for q in report_data.Quantitative:
# # # # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # # # #         story.append(Paragraph(f"• The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2.3 Risk Mitigation and Financial Impact
# # # # #     story.append(Paragraph("2.3 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# # # # #     story.append(Paragraph("The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# # # # #     mitigation_data = [["Metric", "Value (€)"]]
# # # # #     mitigation_data.append(["ALE Before Safeguard", f"€{total_ale:,.0f}"])
# # # # #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# # # # #     mitigation_data.append(["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"])
# # # # #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# # # # #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# # # # #     mitigation_data.append(["ROI", f"{roi:.2f}x"])
    
# # # # #     story.append(create_table_with_style(mitigation_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Financial Justification:</b>", styles['CustomBodyBold']))
# # # # #     mitigation_just = ai_text.get("mitigation_justification", "")
# # # # #     for line in _split_bullets(mitigation_just):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 3. Recommendations
# # # # #     story.append(Paragraph("3. Recommendations", styles['CustomHeading1']))
# # # # #     story.append(Paragraph("Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     recs = ai_text.get("recommendations", "")
# # # # #     for line in _split_bullets(recs):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 4. Conclusion
# # # # #     story.append(Paragraph("4. Conclusion", styles['CustomHeading1']))
# # # # #     story.append(Paragraph(f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.", styles['CustomBody']))

# # # # #     doc.build(story)


# # # # # # --- REPORT 3: Executive Report ---
# # # # # def create_report_three_pdf(report_data, output_path: str, ai_text: dict):
# # # # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # # #     story = []
# # # # #     styles = get_custom_styles()

# # # # #     # Title
# # # # #     story.append(Paragraph("Executive Report", styles['CustomTitle']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 1. Executive Summary
# # # # #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# # # # #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 2. Key Findings
# # # # #     story.append(Paragraph("2. Key Findings", styles['CustomHeading1']))
# # # # #     story.append(Paragraph("The following table summarizes the most critical risks facing the organization:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     findings_data = [["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"]]
# # # # #     for q in report_data.Quantitative:
# # # # #         risk_level = _get_quantitative_risk_level(
# # # # #             q.Annualized_Loss_Expectancy,
# # # # #             report_data.Company_Quantitative_Risk_Criteria
# # # # #         )
# # # # #         findings_data.append([
# # # # #             q.Threat_Agent,
# # # # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # # # #             f"€{q.Annualized_Loss_Expectancy:,.0f}",
# # # # #             risk_level
# # # # #         ])
    
# # # # #     story.append(create_table_with_style(findings_data))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Key Risk Insights:</b>", styles['CustomBodyBold']))
# # # # #     key_findings = ai_text.get("key_findings", "")
# # # # #     for line in _split_bullets(key_findings):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 3. Financial Impact
# # # # #     story.append(Paragraph("3. Financial Impact", styles['CustomHeading1']))
# # # # #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
# # # # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
# # # # #     story.append(Paragraph(_ensure_string(ai_text.get("financial_impact", "")), styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph("<b>Financial Summary:</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph(f"• Current Annual Risk Exposure: €{total_ale:,.0f}", styles['CustomBullet']))
# # # # #     story.append(Paragraph(f"• Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}", styles['CustomBullet']))
# # # # #     story.append(Paragraph(f"• Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}", styles['CustomBullet']))
# # # # #     story.append(Paragraph(f"• Annual Savings: €{cb.Value_of_Safeguard:,.2f}", styles['CustomBullet']))
# # # # #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# # # # #     story.append(Paragraph(f"• Return on Investment: {roi:.2f}x", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 4. Key Recommendations
# # # # #     story.append(Paragraph("4. Key Recommendations", styles['CustomHeading1']))
# # # # #     story.append(Paragraph("The following strategic actions are recommended for Board approval:", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     recs = ai_text.get("key_recommendations", "")
# # # # #     for line in _split_bullets(recs):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # 5. Conclusion
# # # # #     story.append(Paragraph("5. Conclusion", styles['CustomHeading1']))
# # # # #     story.append(Paragraph(f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.", styles['CustomBody']))

# # # # #     doc.build(story)


# # # # # # --- REPORT 4: Risk Acceptance Form ---
# # # # # def create_report_four_pdf(report_data, output_path: str, ai_text: dict):
# # # # #     doc = SimpleDocTemplate(output_path, pagesize=landscape(A4),
# # # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # # #     story = []
# # # # #     styles = get_custom_styles()

# # # # #     # Title
# # # # #     story.append(Paragraph("Risk Acceptance Form", styles['CustomTitle']))
# # # # #     story.append(Spacer(1, 0.2*inch))
    
# # # # #     story.append(Paragraph(f"Company Name: {report_data.Company_Info.Company_ID.strip('{}')}", styles['CustomBody']))
# # # # #     story.append(Paragraph(f"Date Generated: {datetime.now().strftime('%d/%m/%Y')}", styles['CustomBody']))
# # # # #     story.append(Paragraph("Generated with CETBIX SECURITY SYSTEM", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # Observation
# # # # #     story.append(Paragraph("<b>Observation:</b>", styles['CustomBodyBold']))
# # # # #     threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
# # # # #     story.append(Paragraph(f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))

# # # # #     # Duration
# # # # #     story.append(Paragraph("<b>Duration of Acceptance:</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph("12 months from date of signature, unless renewed.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))

# # # # #     # Mitigation Suggestion
# # # # #     story.append(Paragraph("<b>Mitigation Suggestion:</b>", styles['CustomBodyBold']))
# # # # #     recs = ai_text.get("recommendations", "")
# # # # #     for line in _split_bullets(recs):
# # # # #         if line:
# # # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # # #     story.append(Spacer(1, 0.2*inch))

# # # # #     # Work Around
# # # # #     story.append(Paragraph("<b>Work Around / Compensatory Control Applied for Exemption:</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph("Continuous monitoring, quarterly audits, and incident response readiness.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))

# # # # #     # Risk
# # # # #     story.append(Paragraph("<b>Risk:</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph(threats, styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.2*inch))

# # # # #     # Impact
# # # # #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
# # # # #     story.append(Paragraph("<b>Impact:</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph(f"Annual financial impact: €{total_ale:,.2f}", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # CISO & CIO Recommendation
# # # # #     story.append(Paragraph("<b>CISO &amp; CIO Recommendation</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph("❏ Create New Control(s)    ❏ Avoid Risk    ❏ Fix Current Control(s)    ❏ Accept Risk    ❏ Transfer the associated risks as-is to another party:", styles['CustomBody']))
# # # # #     story.append(Paragraph("Enter the party name here: ________________________", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.1*inch))
# # # # #     story.append(Paragraph("CISO Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # # #     story.append(Paragraph("CIO  Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     # Management Signature
# # # # #     story.append(Paragraph("<b>Management Signature</b>", styles['CustomBodyBold']))
# # # # #     story.append(Paragraph("Please answer the following questions:", styles['CustomBody']))
# # # # #     story.append(Paragraph("Do you agree with the identified risk?<br/>If you disagree, please explain why: ________________________", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.05*inch))
# # # # #     story.append(Paragraph("Do you agree with the recommendations?<br/>If you disagree, please explain why: ________________________", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.05*inch))
# # # # #     story.append(Paragraph("Can you propose some other options or actions that could be more effective and less costly (explain) to mitigate risk?<br/>________________________", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.3*inch))

# # # # #     story.append(Paragraph("Signing below is the acknowledgement and acceptance of the risk outlined in the initial section of this document. Please stamp this document to seal this acceptance.", styles['CustomBody']))
# # # # #     story.append(Spacer(1, 0.15*inch))
# # # # #     story.append(Paragraph("Data Owner Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # # #     story.append(Paragraph("Risk Owner Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # # #     story.append(Paragraph("Management  Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))

# # # # #     doc.build(story)

# # # # # ----------------------new code by removig hardcoded things------------------

# # # # from reportlab.lib import colors
# # # # from reportlab.lib.pagesizes import letter, landscape, A4
# # # # from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # # # from reportlab.lib.units import inch
# # # # from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
# # # # from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
# # # # from reportlab.pdfbase import pdfmetrics
# # # # from reportlab.pdfbase.ttfonts import TTFont
# # # # from datetime import datetime
# # # # import re

# # # # # Register Times New Roman (using reportlab's built-in Times-Roman)
# # # # # Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic are available by default

# # # # # --- Helper Functions ---
# # # # def _ensure_string(value) -> str:
# # # #     """Convert any AI response value to a clean string."""
# # # #     if isinstance(value, str):
# # # #         return value
# # # #     elif isinstance(value, (list, tuple)):
# # # #         return "• " + "\n• ".join(str(item).strip() for item in value if str(item).strip())
# # # #     elif isinstance(value, dict):
# # # #         return str(value)
# # # #     else:
# # # #         return str(value)

# # # # def _split_bullets(text: str):
# # # #     """Split a string by '•' and clean items."""
# # # #     if not text:
# # # #         return []
# # # #     parts = text.split("•")
# # # #     items = []
# # # #     for part in parts:
# # # #         cleaned = part.strip()
# # # #         if cleaned:
# # # #             items.append(cleaned)
# # # #     return items

# # # # def parse_currency_range(range_str: str) -> tuple[float, float]:
# # # #     """Parse currency range"""
# # # #     try:
# # # #         parts = re.findall(r'\d+\.?\d*', range_str)
# # # #         multiplier = 1
        
# # # #         if 'million' in range_str.lower():
# # # #             multiplier = 1_000_000
# # # #         elif 'billion' in range_str.lower():
# # # #             multiplier = 1_000_000_000
# # # #         elif 'thousand' in range_str.lower() or 'k' in range_str.lower():
# # # #             multiplier = 1_000
        
# # # #         if len(parts) >= 2:
# # # #             return (float(parts[0]) * multiplier, float(parts[1]) * multiplier)
# # # #         elif len(parts) == 1:
# # # #             if '+' in range_str:
# # # #                 return (float(parts[0]) * multiplier, float('inf'))
# # # #             else:
# # # #                 return (0, float(parts[0]) * multiplier)
# # # #         return (0.0, 0.0)
# # # #     except:
# # # #         return (0.0, 0.0)

# # # # def parse_percentage_range(range_str: str) -> tuple[float, float]:
# # # #     """Parse percentage range"""
# # # #     try:
# # # #         parts = re.findall(r'\d+\.?\d*', range_str)
# # # #         if len(parts) >= 2:
# # # #             return (float(parts[0]), float(parts[1]))
# # # #         elif len(parts) == 1:
# # # #             return (float(parts[0]), float('inf'))
# # # #         return (0.0, 0.0)
# # # #     except:
# # # #         return (0.0, 0.0)

# # # # def _get_quantitative_risk_level(ale: float, criteria) -> str:
# # # #     """Dynamically determine risk level"""
# # # #     sorted_criteria = []
# # # #     for range_str, level in criteria.criteria.items():
# # # #         lower, upper = parse_currency_range(range_str)
# # # #         sorted_criteria.append((lower, upper, level))
    
# # # #     sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
# # # #     for lower, upper, level in sorted_criteria:
# # # #         if ale >= lower:
# # # #             return level
    
# # # #     return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

# # # # def _get_qualitative_status(risk_pct: float, criteria) -> str:
# # # #     """Dynamically determine qualitative risk status"""
# # # #     sorted_criteria = []
# # # #     for range_str, status in criteria.criteria.items():
# # # #         lower, upper = parse_percentage_range(range_str)
# # # #         sorted_criteria.append((lower, upper, status))
    
# # # #     sorted_criteria.sort(key=lambda x: x[0])
    
# # # #     for lower, upper, status in sorted_criteria:
# # # #         if lower <= risk_pct < upper:
# # # #             return status
    
# # # #     return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

# # # # def _get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
# # # #     """Calculate qualitative risk percentage"""
# # # #     raw = impact * likelihood * (6 - controllability)
# # # #     return min(100.0, (raw / 125.0) * 100)

# # # # # --- Custom Styles with Times New Roman ---
# # # # def get_custom_styles():
# # # #     """Get custom styles with Times-Roman font"""
# # # #     styles = getSampleStyleSheet()
    
# # # #     # Title style
# # # #     styles.add(ParagraphStyle(
# # # #         name='CustomTitle',
# # # #         parent=styles['Heading1'],
# # # #         fontName='Times-Bold',
# # # #         fontSize=16,
# # # #         textColor=colors.black,
# # # #         spaceAfter=12,
# # # #         alignment=TA_CENTER
# # # #     ))
    
# # # #     # Heading 1
# # # #     styles.add(ParagraphStyle(
# # # #         name='CustomHeading1',
# # # #         parent=styles['Heading1'],
# # # #         fontName='Times-Bold',
# # # #         fontSize=14,
# # # #         textColor=colors.black,
# # # #         spaceAfter=6,
# # # #         spaceBefore=12,
# # # #         alignment=TA_LEFT
# # # #     ))
    
# # # #     # Heading 2
# # # #     styles.add(ParagraphStyle(
# # # #         name='CustomHeading2',
# # # #         parent=styles['Heading2'],
# # # #         fontName='Times-Bold',
# # # #         fontSize=12,
# # # #         textColor=colors.black,
# # # #         spaceAfter=4,
# # # #         spaceBefore=10,
# # # #         alignment=TA_LEFT
# # # #     ))
    
# # # #     # Normal body text
# # # #     styles.add(ParagraphStyle(
# # # #         name='CustomBody',
# # # #         parent=styles['Normal'],
# # # #         fontName='Times-Roman',
# # # #         fontSize=11,
# # # #         textColor=colors.black,
# # # #         alignment=TA_JUSTIFY,
# # # #         spaceAfter=6
# # # #     ))
    
# # # #     # Bold body text
# # # #     styles.add(ParagraphStyle(
# # # #         name='CustomBodyBold',
# # # #         parent=styles['Normal'],
# # # #         fontName='Times-Bold',
# # # #         fontSize=11,
# # # #         textColor=colors.black,
# # # #         alignment=TA_LEFT,
# # # #         spaceAfter=6
# # # #     ))
    
# # # #     # Bullet point style
# # # #     styles.add(ParagraphStyle(
# # # #         name='CustomBullet',
# # # #         parent=styles['Normal'],
# # # #         fontName='Times-Roman',
# # # #         fontSize=11,
# # # #         textColor=colors.black,
# # # #         leftIndent=20,
# # # #         bulletIndent=10,
# # # #         spaceAfter=4
# # # #     ))
    
# # # #     return styles

# # # # def create_table_with_style(data, col_widths=None):
# # # #     """Create a professional table with Times-Roman font"""
# # # #     table = Table(data, colWidths=col_widths)
# # # #     table.setStyle(TableStyle([
# # # #         # Header row
# # # #         ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
# # # #         ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
# # # #         ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
# # # #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# # # #         ('FONTSIZE', (0, 0), (-1, 0), 11),
# # # #         ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
# # # #         # Body rows
# # # #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# # # #         ('FONTSIZE', (0, 1), (-1, -1), 11),
# # # #         ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
# # # #         ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
# # # #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# # # #         ('TOPPADDING', (0, 1), (-1, -1), 8),
# # # #         ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
# # # #     ]))
# # # #     return table


# # # # # --- REPORT 1: Technical Risk Assessment ---
# # # # def create_report_one_pdf(report_data, output_path: str, ai_text: dict):
# # # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # #     story = []
# # # #     styles = get_custom_styles()

# # # #     # Title
# # # #     story.append(Paragraph("Technical Risk Assessment Report", styles['CustomTitle']))
# # # #     story.append(Spacer(1, 0.15*inch))

# # # #     # 1. Company Overview
# # # #     story.append(Paragraph("1. Company Overview", styles['CustomHeading1']))
# # # #     story.append(Paragraph(f"• Company Name: {report_data.Company_Info.Company_ID}", styles['CustomBullet']))
# # # #     story.append(Paragraph(f"• Asset Value: {report_data.Company_Info.Asset_Value}", styles['CustomBullet']))
# # # #     story.append(Paragraph(f"• Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}", styles['CustomBullet']))
    
# # # #     story.append(Paragraph("This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.1*inch))

# # # #     # 2. Quantitative Risk Assessment
# # # #     story.append(Paragraph("2. Quantitative Risk Assessment", styles['CustomHeading1']))

# # # #     # 2.1 Risk Calculations
# # # #     story.append(Paragraph("2.1 Risk Calculations", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:", styles['CustomBody']))
    
# # # #     story.append(Paragraph("• Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)", styles['CustomBullet']))
# # # #     story.append(Paragraph("• Annualized Loss Expectancy (ALE): ALE = SLE × ARO", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.1*inch))

# # # #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# # # #     total_ale_before = 0
# # # #     for q in report_data.Quantitative:
# # # #         ale = q.Annualized_Loss_Expectancy
# # # #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# # # #         total_ale_before += ale
# # # #         q_data.append([
# # # #             q.Threat_Agent,
# # # #             f"{q.Exposure_Factor}%",
# # # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # # #             str(q.Annual_Rate_of_Occurrence),
# # # #             f"€{ale:,.0f}",
# # # #             risk_level
# # # #         ])
    
# # # #     story.append(create_table_with_style(q_data))
# # # #     story.append(Spacer(1, 0.15*inch))
# # # #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale_before:,.0f}</b>", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2.2 Likelihood
# # # #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# # # #     for q in report_data.Quantitative:
# # # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # # #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# # # #     story.append(create_table_with_style(likelihood_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # #     likelihood_text = ai_text.get("likelihood_interpretation", "")
# # # #     for line in _split_bullets(likelihood_text):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2.3 SLE Impact
# # # #     story.append(Paragraph("2.3 Immediate Cost Impact (SLE)", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     sle_data = [["Threat Agent", "SLE (€)"]]
# # # #     for q in report_data.Quantitative:
# # # #         sle_data.append([q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"])
    
# # # #     story.append(create_table_with_style(sle_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # #     sle_text = ai_text.get("sle_interpretation", "")
# # # #     for line in _split_bullets(sle_text):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2.4 Mitigation Impact
# # # #     story.append(Paragraph("2.4 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# # # #     story.append(Paragraph("Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# # # #     mitigation_data = [["Parameter", "Value (€)"]]
# # # #     mitigation_data.append(["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"])
# # # #     mitigation_data.append(["Deductible", f"€{cb.Deductible:,.0f}"])
# # # #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# # # #     mitigation_data.append(["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"])
# # # #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# # # #     mitigation_data.append(["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"])
    
# # # #     story.append(create_table_with_style(mitigation_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # #     mitigation_text = ai_text.get("mitigation_interpretation", "")
# # # #     for line in _split_bullets(mitigation_text):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 3. Qualitative Assessment
# # # #     story.append(Paragraph("3. Qualitative Risk Assessment", styles['CustomHeading1']))
# # # #     story.append(Paragraph("The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     qual_data = [["Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"]]
# # # #     for qual in report_data.Qualitative:
# # # #         calc_pct = _get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
# # # #         status = _get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
# # # #         risk_score = qual.Impact * qual.Likelihood * qual.Controllability
# # # #         qual_data.append([
# # # #             qual.Threat,
# # # #             qual.Vulnerability,
# # # #             str(qual.Impact),
# # # #             str(qual.Likelihood),
# # # #             str(qual.Controllability),
# # # #             str(risk_score),
# # # #             status
# # # #         ])
    
# # # #     story.append(create_table_with_style(qual_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # #     qual_text = ai_text.get("qualitative_interpretation", "")
# # # #     for line in _split_bullets(qual_text):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 4. Risk Acceptance Criteria
# # # #     story.append(Paragraph("4. Risk Acceptance", styles['CustomHeading1']))
# # # #     story.append(Spacer(1, 0.1*inch))
    
# # # #     story.append(Paragraph("4.1 Qualitative Risk Acceptance", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The company's qualitative risk acceptance criteria are defined as follows:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.1*inch))
    
# # # #     qual_criteria_data = [["Risk Percentage", "Acceptance Level"]]
# # # #     for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
# # # #         qual_criteria_data.append([range_str, status])
# # # #     story.append(create_table_with_style(qual_criteria_data))
# # # #     story.append(Spacer(1, 0.3*inch))
    
# # # #     story.append(Paragraph("4.2 Quantitative Business Impact", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The company's quantitative risk criteria based on business impact are:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.1*inch))
    
# # # #     quant_criteria_data = [["Business Impact (€)", "Risk Level"]]
# # # #     for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
# # # #         quant_criteria_data.append([range_str, level])
# # # #     story.append(create_table_with_style(quant_criteria_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # #     risk_level = _get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)
# # # #     story.append(Paragraph(f"• Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{risk_level}' risk category.", styles['CustomBullet']))
    
# # # #     # Use AI-generated risk acceptance statement
# # # #     risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
# # # #     story.append(Paragraph(risk_acceptance_text, styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 5. Expected Losses Over 5 Years
# # # #     story.append(Paragraph("5. Expected Losses Over 5-Year Horizon", styles['CustomHeading1']))
# # # #     story.append(Paragraph("The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Analysis:</b>", styles['CustomBodyBold']))
# # # #     five_year_text = ai_text.get("five_year_projection", "")
# # # #     for line in _split_bullets(five_year_text):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 6. Summary and Recommendations
# # # #     story.append(Paragraph("6. Summary and Recommendations", styles['CustomHeading1']))
# # # #     story.append(Spacer(1, 0.1*inch))
    
# # # #     sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
# # # #     story.append(Paragraph("<b>Highest Priority Risks:</b>", styles['CustomBodyBold']))
# # # #     for threat in sorted_threats[:3]:
# # # #         risk_level = _get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
# # # #         story.append(Paragraph(f"• {threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Key Recommendations:</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph(f"• Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.", styles['CustomBullet']))
    
# # # #     # Add AI-generated specific recommendations
# # # #     key_recs_text = ai_text.get("key_recommendations", "")
# # # #     for line in _split_bullets(key_recs_text):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))

# # # #     doc.build(story)


# # # # # --- REPORT 2: Professional Analysis Report ---
# # # # def create_report_two_pdf(report_data, output_path: str, ai_text: dict):
# # # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # #     story = []
# # # #     styles = get_custom_styles()

# # # #     # Title
# # # #     story.append(Paragraph("Professional Analysis Report", styles['CustomTitle']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 1. Executive Summary
# # # #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# # # #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2. Risk Findings and Insights
# # # #     story.append(Paragraph("2. Risk Findings and Insights", styles['CustomHeading1']))
# # # #     story.append(Spacer(1, 0.1*inch))

# # # #     # 2.1 Quantitative Risk Assessment
# # # #     story.append(Paragraph("2.1 Quantitative Risk Assessment", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# # # #     total_ale = 0
# # # #     for q in report_data.Quantitative:
# # # #         ale = q.Annualized_Loss_Expectancy
# # # #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# # # #         total_ale += ale
# # # #         q_data.append([
# # # #             q.Threat_Agent,
# # # #             f"{q.Exposure_Factor}%",
# # # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # # #             str(q.Annual_Rate_of_Occurrence),
# # # #             f"€{ale:,.0f}",
# # # #             risk_level
# # # #         ])
    
# # # #     story.append(create_table_with_style(q_data))
# # # #     story.append(Spacer(1, 0.15*inch))
# # # #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale:,.0f}</b>", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Quantitative Analysis:</b>", styles['CustomBodyBold']))
# # # #     quant_insights = ai_text.get("quantitative_insights", "")
# # # #     for line in _split_bullets(quant_insights):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2.2 Likelihood Analysis
# # # #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# # # #     for q in report_data.Quantitative:
# # # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # # #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# # # #     story.append(create_table_with_style(likelihood_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # # #     for q in report_data.Quantitative:
# # # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # # #         story.append(Paragraph(f"• The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2.3 Risk Mitigation and Financial Impact
# # # #     story.append(Paragraph("2.3 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# # # #     story.append(Paragraph("The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# # # #     mitigation_data = [["Metric", "Value (€)"]]
# # # #     mitigation_data.append(["ALE Before Safeguard", f"€{total_ale:,.0f}"])
# # # #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# # # #     mitigation_data.append(["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"])
# # # #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# # # #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# # # #     mitigation_data.append(["ROI", f"{roi:.2f}x"])
    
# # # #     story.append(create_table_with_style(mitigation_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Financial Justification:</b>", styles['CustomBodyBold']))
# # # #     mitigation_just = ai_text.get("mitigation_justification", "")
# # # #     for line in _split_bullets(mitigation_just):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 3. Recommendations
# # # #     story.append(Paragraph("3. Recommendations", styles['CustomHeading1']))
# # # #     story.append(Paragraph("Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     recs = ai_text.get("recommendations", "")
# # # #     for line in _split_bullets(recs):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 4. Conclusion
# # # #     story.append(Paragraph("4. Conclusion", styles['CustomHeading1']))
# # # #     story.append(Paragraph(f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.", styles['CustomBody']))

# # # #     doc.build(story)


# # # # # --- REPORT 3: Executive Report ---
# # # # def create_report_three_pdf(report_data, output_path: str, ai_text: dict):
# # # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # #     story = []
# # # #     styles = get_custom_styles()

# # # #     # Title
# # # #     story.append(Paragraph("Executive Report", styles['CustomTitle']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 1. Executive Summary
# # # #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# # # #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 2. Key Findings
# # # #     story.append(Paragraph("2. Key Findings", styles['CustomHeading1']))
# # # #     story.append(Paragraph("The following table summarizes the most critical risks facing the organization:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     findings_data = [["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"]]
# # # #     for q in report_data.Quantitative:
# # # #         risk_level = _get_quantitative_risk_level(
# # # #             q.Annualized_Loss_Expectancy,
# # # #             report_data.Company_Quantitative_Risk_Criteria
# # # #         )
# # # #         findings_data.append([
# # # #             q.Threat_Agent,
# # # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # # #             f"€{q.Annualized_Loss_Expectancy:,.0f}",
# # # #             risk_level
# # # #         ])
    
# # # #     story.append(create_table_with_style(findings_data))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Key Risk Insights:</b>", styles['CustomBodyBold']))
# # # #     key_findings = ai_text.get("key_findings", "")
# # # #     for line in _split_bullets(key_findings):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 3. Financial Impact
# # # #     story.append(Paragraph("3. Financial Impact", styles['CustomHeading1']))
# # # #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
# # # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
# # # #     story.append(Paragraph(_ensure_string(ai_text.get("financial_impact", "")), styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph("<b>Financial Summary:</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph(f"• Current Annual Risk Exposure: €{total_ale:,.0f}", styles['CustomBullet']))
# # # #     story.append(Paragraph(f"• Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}", styles['CustomBullet']))
# # # #     story.append(Paragraph(f"• Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}", styles['CustomBullet']))
# # # #     story.append(Paragraph(f"• Annual Savings: €{cb.Value_of_Safeguard:,.2f}", styles['CustomBullet']))
# # # #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# # # #     story.append(Paragraph(f"• Return on Investment: {roi:.2f}x", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 4. Key Recommendations
# # # #     story.append(Paragraph("4. Key Recommendations", styles['CustomHeading1']))
# # # #     story.append(Paragraph("The following strategic actions are recommended for Board approval:", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     recs = ai_text.get("key_recommendations", "")
# # # #     for line in _split_bullets(recs):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # 5. Conclusion
# # # #     story.append(Paragraph("5. Conclusion", styles['CustomHeading1']))
# # # #     story.append(Paragraph(f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.", styles['CustomBody']))

# # # #     doc.build(story)


# # # # # --- REPORT 4: Risk Acceptance Form ---
# # # # def create_report_four_pdf(report_data, output_path: str, ai_text: dict):
# # # #     doc = SimpleDocTemplate(output_path, pagesize=landscape(A4),
# # # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # # #                            leftMargin=1*inch, rightMargin=1*inch)
# # # #     story = []
# # # #     styles = get_custom_styles()

# # # #     # Title
# # # #     story.append(Paragraph("Risk Acceptance Form", styles['CustomTitle']))
# # # #     story.append(Spacer(1, 0.2*inch))
    
# # # #     story.append(Paragraph(f"Company Name: {report_data.Company_Info.Company_ID.strip('{}')}", styles['CustomBody']))
# # # #     story.append(Paragraph(f"Date Generated: {datetime.now().strftime('%d/%m/%Y')}", styles['CustomBody']))
# # # #     story.append(Paragraph("Generated with CETBIX SECURITY SYSTEM", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # Observation
# # # #     story.append(Paragraph("<b>Observation:</b>", styles['CustomBodyBold']))
# # # #     threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
# # # #     story.append(Paragraph(f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties.", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))

# # # #     # Duration
# # # #     story.append(Paragraph("<b>Duration of Acceptance:</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph("12 months from date of signature, unless renewed.", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))

# # # #     # Mitigation Suggestion
# # # #     story.append(Paragraph("<b>Mitigation Suggestion:</b>", styles['CustomBodyBold']))
# # # #     recs = ai_text.get("recommendations", "")
# # # #     for line in _split_bullets(recs):
# # # #         if line:
# # # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # # #     story.append(Spacer(1, 0.2*inch))

# # # #     # Work Around
# # # #     story.append(Paragraph("<b>Work Around / Compensatory Control Applied for Exemption:</b>", styles['CustomBodyBold']))
# # # #     compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
# # # #     story.append(Paragraph(compensatory_text, styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))

# # # #     # Risk
# # # #     story.append(Paragraph("<b>Risk:</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph(threats, styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.2*inch))

# # # #     # Impact
# # # #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
# # # #     story.append(Paragraph("<b>Impact:</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph(f"Annual financial impact: €{total_ale:,.2f}", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # CISO & CIO Recommendation
# # # #     story.append(Paragraph("<b>CISO &amp; CIO Recommendation</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph("❏ Create New Control(s)    ❏ Avoid Risk    ❏ Fix Current Control(s)    ❏ Accept Risk    ❏ Transfer the associated risks as-is to another party:", styles['CustomBody']))
# # # #     story.append(Paragraph("Enter the party name here: ________________________", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.1*inch))
# # # #     story.append(Paragraph("CISO Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # #     story.append(Paragraph("CIO  Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     # Management Signature
# # # #     story.append(Paragraph("<b>Management Signature</b>", styles['CustomBodyBold']))
# # # #     story.append(Paragraph("Please answer the following questions:", styles['CustomBody']))
# # # #     story.append(Paragraph("Do you agree with the identified risk?<br/>If you disagree, please explain why: ________________________", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.05*inch))
# # # #     story.append(Paragraph("Do you agree with the recommendations?<br/>If you disagree, please explain why: ________________________", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.05*inch))
# # # #     story.append(Paragraph("Can you propose some other options or actions that could be more effective and less costly (explain) to mitigate risk?<br/>________________________", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.3*inch))

# # # #     story.append(Paragraph("Signing below is the acknowledgement and acceptance of the risk outlined in the initial section of this document. Please stamp this document to seal this acceptance.", styles['CustomBody']))
# # # #     story.append(Spacer(1, 0.15*inch))
# # # #     story.append(Paragraph("Data Owner Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # #     story.append(Paragraph("Risk Owner Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))
# # # #     story.append(Paragraph("Management  Name: ________________________   Signature: ____________   Date: ____________", styles['CustomBody']))

# # # #     doc.build(story)


# # # # ----------------testing report 4--------------------

# # # from reportlab.lib import colors
# # # from reportlab.lib.pagesizes import letter, landscape, A4
# # # from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # # from reportlab.lib.units import inch
# # # from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
# # # from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
# # # from reportlab.pdfbase import pdfmetrics
# # # from reportlab.pdfbase.ttfonts import TTFont
# # # from datetime import datetime
# # # import re

# # # # Register Times New Roman (using reportlab's built-in Times-Roman)
# # # # Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic are available by default

# # # # --- Helper Functions ---
# # # def _ensure_string(value) -> str:
# # #     """Convert any AI response value to a clean string."""
# # #     if isinstance(value, str):
# # #         return value
# # #     elif isinstance(value, (list, tuple)):
# # #         return "• " + "\n• ".join(str(item).strip() for item in value if str(item).strip())
# # #     elif isinstance(value, dict):
# # #         return str(value)
# # #     else:
# # #         return str(value)

# # # def _split_bullets(text: str):
# # #     """Split a string by '•' and clean items."""
# # #     if not text:
# # #         return []
# # #     parts = text.split("•")
# # #     items = []
# # #     for part in parts:
# # #         cleaned = part.strip()
# # #         if cleaned:
# # #             items.append(cleaned)
# # #     return items

# # # def parse_currency_range(range_str: str) -> tuple[float, float]:
# # #     """Parse currency range"""
# # #     try:
# # #         parts = re.findall(r'\d+\.?\d*', range_str)
# # #         multiplier = 1
        
# # #         if 'million' in range_str.lower():
# # #             multiplier = 1_000_000
# # #         elif 'billion' in range_str.lower():
# # #             multiplier = 1_000_000_000
# # #         elif 'thousand' in range_str.lower() or 'k' in range_str.lower():
# # #             multiplier = 1_000
        
# # #         if len(parts) >= 2:
# # #             return (float(parts[0]) * multiplier, float(parts[1]) * multiplier)
# # #         elif len(parts) == 1:
# # #             if '+' in range_str:
# # #                 return (float(parts[0]) * multiplier, float('inf'))
# # #             else:
# # #                 return (0, float(parts[0]) * multiplier)
# # #         return (0.0, 0.0)
# # #     except:
# # #         return (0.0, 0.0)

# # # def parse_percentage_range(range_str: str) -> tuple[float, float]:
# # #     """Parse percentage range"""
# # #     try:
# # #         parts = re.findall(r'\d+\.?\d*', range_str)
# # #         if len(parts) >= 2:
# # #             return (float(parts[0]), float(parts[1]))
# # #         elif len(parts) == 1:
# # #             return (float(parts[0]), float('inf'))
# # #         return (0.0, 0.0)
# # #     except:
# # #         return (0.0, 0.0)

# # # def _get_quantitative_risk_level(ale: float, criteria) -> str:
# # #     """Dynamically determine risk level"""
# # #     sorted_criteria = []
# # #     for range_str, level in criteria.criteria.items():
# # #         lower, upper = parse_currency_range(range_str)
# # #         sorted_criteria.append((lower, upper, level))
    
# # #     sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
# # #     for lower, upper, level in sorted_criteria:
# # #         if ale >= lower:
# # #             return level
    
# # #     return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

# # # def _get_qualitative_status(risk_pct: float, criteria) -> str:
# # #     """Dynamically determine qualitative risk status"""
# # #     sorted_criteria = []
# # #     for range_str, status in criteria.criteria.items():
# # #         lower, upper = parse_percentage_range(range_str)
# # #         sorted_criteria.append((lower, upper, status))
    
# # #     sorted_criteria.sort(key=lambda x: x[0])
    
# # #     for lower, upper, status in sorted_criteria:
# # #         if lower <= risk_pct < upper:
# # #             return status
    
# # #     return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

# # # def _get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
# # #     """Calculate qualitative risk percentage"""
# # #     raw = impact * likelihood * (6 - controllability)
# # #     return min(100.0, (raw / 125.0) * 100)

# # # # --- Custom Styles with Times New Roman ---
# # # def get_custom_styles():
# # #     """Get custom styles with Times-Roman font"""
# # #     styles = getSampleStyleSheet()
    
# # #     # Title style
# # #     styles.add(ParagraphStyle(
# # #         name='CustomTitle',
# # #         parent=styles['Heading1'],
# # #         fontName='Times-Bold',
# # #         fontSize=16,
# # #         textColor=colors.black,
# # #         spaceAfter=12,
# # #         alignment=TA_CENTER
# # #     ))
    
# # #     # Heading 1
# # #     styles.add(ParagraphStyle(
# # #         name='CustomHeading1',
# # #         parent=styles['Heading1'],
# # #         fontName='Times-Bold',
# # #         fontSize=14,
# # #         textColor=colors.black,
# # #         spaceAfter=6,
# # #         spaceBefore=12,
# # #         alignment=TA_LEFT
# # #     ))
    
# # #     # Heading 2
# # #     styles.add(ParagraphStyle(
# # #         name='CustomHeading2',
# # #         parent=styles['Heading2'],
# # #         fontName='Times-Bold',
# # #         fontSize=12,
# # #         textColor=colors.black,
# # #         spaceAfter=4,
# # #         spaceBefore=10,
# # #         alignment=TA_LEFT
# # #     ))
    
# # #     # Normal body text
# # #     styles.add(ParagraphStyle(
# # #         name='CustomBody',
# # #         parent=styles['Normal'],
# # #         fontName='Times-Roman',
# # #         fontSize=11,
# # #         textColor=colors.black,
# # #         alignment=TA_JUSTIFY,
# # #         spaceAfter=6
# # #     ))
    
# # #     # Bold body text
# # #     styles.add(ParagraphStyle(
# # #         name='CustomBodyBold',
# # #         parent=styles['Normal'],
# # #         fontName='Times-Bold',
# # #         fontSize=11,
# # #         textColor=colors.black,
# # #         alignment=TA_LEFT,
# # #         spaceAfter=6
# # #     ))
    
# # #     # Bullet point style
# # #     styles.add(ParagraphStyle(
# # #         name='CustomBullet',
# # #         parent=styles['Normal'],
# # #         fontName='Times-Roman',
# # #         fontSize=11,
# # #         textColor=colors.black,
# # #         leftIndent=20,
# # #         bulletIndent=10,
# # #         spaceAfter=4
# # #     ))
    
# # #     return styles

# # # def create_table_with_style(data, col_widths=None):
# # #     """Create a professional table with Times-Roman font"""
# # #     table = Table(data, colWidths=col_widths)
# # #     table.setStyle(TableStyle([
# # #         # Header row
# # #         ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
# # #         ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
# # #         ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
# # #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# # #         ('FONTSIZE', (0, 0), (-1, 0), 11),
# # #         ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
# # #         # Body rows
# # #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# # #         ('FONTSIZE', (0, 1), (-1, -1), 11),
# # #         ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
# # #         ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
# # #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# # #         ('TOPPADDING', (0, 1), (-1, -1), 8),
# # #         ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
# # #     ]))
# # #     return table


# # # # --- REPORT 1: Technical Risk Assessment ---
# # # def create_report_one_pdf(report_data, output_path: str, ai_text: dict):
# # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # #                            leftMargin=1*inch, rightMargin=1*inch)
# # #     story = []
# # #     styles = get_custom_styles()

# # #     # Title
# # #     story.append(Paragraph("Technical Risk Assessment Report", styles['CustomTitle']))
# # #     story.append(Spacer(1, 0.15*inch))

# # #     # 1. Company Overview
# # #     story.append(Paragraph("1. Company Overview", styles['CustomHeading1']))
# # #     story.append(Paragraph(f"• Company Name: {report_data.Company_Info.Company_ID}", styles['CustomBullet']))
# # #     story.append(Paragraph(f"• Asset Value: {report_data.Company_Info.Asset_Value}", styles['CustomBullet']))
# # #     story.append(Paragraph(f"• Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}", styles['CustomBullet']))
    
# # #     story.append(Paragraph("This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.1*inch))

# # #     # 2. Quantitative Risk Assessment
# # #     story.append(Paragraph("2. Quantitative Risk Assessment", styles['CustomHeading1']))

# # #     # 2.1 Risk Calculations
# # #     story.append(Paragraph("2.1 Risk Calculations", styles['CustomHeading2']))
# # #     story.append(Paragraph("The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:", styles['CustomBody']))
    
# # #     story.append(Paragraph("• Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)", styles['CustomBullet']))
# # #     story.append(Paragraph("• Annualized Loss Expectancy (ALE): ALE = SLE × ARO", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.1*inch))

# # #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# # #     total_ale_before = 0
# # #     for q in report_data.Quantitative:
# # #         ale = q.Annualized_Loss_Expectancy
# # #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# # #         total_ale_before += ale
# # #         q_data.append([
# # #             q.Threat_Agent,
# # #             f"{q.Exposure_Factor}%",
# # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # #             str(q.Annual_Rate_of_Occurrence),
# # #             f"€{ale:,.0f}",
# # #             risk_level
# # #         ])
    
# # #     story.append(create_table_with_style(q_data))
# # #     story.append(Spacer(1, 0.15*inch))
# # #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale_before:,.0f}</b>", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2.2 Likelihood
# # #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# # #     story.append(Paragraph("The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# # #     for q in report_data.Quantitative:
# # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# # #     story.append(create_table_with_style(likelihood_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # #     likelihood_text = ai_text.get("likelihood_interpretation", "")
# # #     for line in _split_bullets(likelihood_text):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2.3 SLE Impact
# # #     story.append(Paragraph("2.3 Immediate Cost Impact (SLE)", styles['CustomHeading2']))
# # #     story.append(Paragraph("The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     sle_data = [["Threat Agent", "SLE (€)"]]
# # #     for q in report_data.Quantitative:
# # #         sle_data.append([q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"])
    
# # #     story.append(create_table_with_style(sle_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # #     sle_text = ai_text.get("sle_interpretation", "")
# # #     for line in _split_bullets(sle_text):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2.4 Mitigation Impact
# # #     story.append(Paragraph("2.4 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# # #     story.append(Paragraph("Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# # #     mitigation_data = [["Parameter", "Value (€)"]]
# # #     mitigation_data.append(["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"])
# # #     mitigation_data.append(["Deductible", f"€{cb.Deductible:,.0f}"])
# # #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# # #     mitigation_data.append(["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"])
# # #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# # #     mitigation_data.append(["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"])
    
# # #     story.append(create_table_with_style(mitigation_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # #     mitigation_text = ai_text.get("mitigation_interpretation", "")
# # #     for line in _split_bullets(mitigation_text):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 3. Qualitative Assessment
# # #     story.append(Paragraph("3. Qualitative Risk Assessment", styles['CustomHeading1']))
# # #     story.append(Paragraph("The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     qual_data = [["Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"]]
# # #     for qual in report_data.Qualitative:
# # #         calc_pct = _get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
# # #         status = _get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
# # #         risk_score = qual.Impact * qual.Likelihood * qual.Controllability
# # #         qual_data.append([
# # #             qual.Threat,
# # #             qual.Vulnerability,
# # #             str(qual.Impact),
# # #             str(qual.Likelihood),
# # #             str(qual.Controllability),
# # #             str(risk_score),
# # #             status
# # #         ])
    
# # #     story.append(create_table_with_style(qual_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # #     qual_text = ai_text.get("qualitative_interpretation", "")
# # #     for line in _split_bullets(qual_text):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 4. Risk Acceptance Criteria
# # #     story.append(Paragraph("4. Risk Acceptance", styles['CustomHeading1']))
# # #     story.append(Spacer(1, 0.1*inch))
    
# # #     story.append(Paragraph("4.1 Qualitative Risk Acceptance", styles['CustomHeading2']))
# # #     story.append(Paragraph("The company's qualitative risk acceptance criteria are defined as follows:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.1*inch))
    
# # #     qual_criteria_data = [["Risk Percentage", "Acceptance Level"]]
# # #     for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
# # #         qual_criteria_data.append([range_str, status])
# # #     story.append(create_table_with_style(qual_criteria_data))
# # #     story.append(Spacer(1, 0.3*inch))
    
# # #     story.append(Paragraph("4.2 Quantitative Business Impact", styles['CustomHeading2']))
# # #     story.append(Paragraph("The company's quantitative risk criteria based on business impact are:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.1*inch))
    
# # #     quant_criteria_data = [["Business Impact (€)", "Risk Level"]]
# # #     for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
# # #         quant_criteria_data.append([range_str, level])
# # #     story.append(create_table_with_style(quant_criteria_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # #     risk_level = _get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)
# # #     story.append(Paragraph(f"• Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{risk_level}' risk category.", styles['CustomBullet']))
    
# # #     # Use AI-generated risk acceptance statement
# # #     risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
# # #     story.append(Paragraph(risk_acceptance_text, styles['CustomBody']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 5. Expected Losses Over 5 Years
# # #     story.append(Paragraph("5. Expected Losses Over 5-Year Horizon", styles['CustomHeading1']))
# # #     story.append(Paragraph("The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Analysis:</b>", styles['CustomBodyBold']))
# # #     five_year_text = ai_text.get("five_year_projection", "")
# # #     for line in _split_bullets(five_year_text):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 6. Summary and Recommendations
# # #     story.append(Paragraph("6. Summary and Recommendations", styles['CustomHeading1']))
# # #     story.append(Spacer(1, 0.1*inch))
    
# # #     sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
# # #     story.append(Paragraph("<b>Highest Priority Risks:</b>", styles['CustomBodyBold']))
# # #     for threat in sorted_threats[:3]:
# # #         risk_level = _get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
# # #         story.append(Paragraph(f"• {threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Key Recommendations:</b>", styles['CustomBodyBold']))
# # #     story.append(Paragraph(f"• Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.", styles['CustomBullet']))
    
# # #     # Add AI-generated specific recommendations
# # #     key_recs_text = ai_text.get("key_recommendations", "")
# # #     for line in _split_bullets(key_recs_text):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))

# # #     doc.build(story)


# # # # --- REPORT 2: Professional Analysis Report ---
# # # def create_report_two_pdf(report_data, output_path: str, ai_text: dict):
# # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # #                            leftMargin=1*inch, rightMargin=1*inch)
# # #     story = []
# # #     styles = get_custom_styles()

# # #     # Title
# # #     story.append(Paragraph("Professional Analysis Report", styles['CustomTitle']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 1. Executive Summary
# # #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# # #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2. Risk Findings and Insights
# # #     story.append(Paragraph("2. Risk Findings and Insights", styles['CustomHeading1']))
# # #     story.append(Spacer(1, 0.1*inch))

# # #     # 2.1 Quantitative Risk Assessment
# # #     story.append(Paragraph("2.1 Quantitative Risk Assessment", styles['CustomHeading2']))
# # #     story.append(Paragraph("The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# # #     total_ale = 0
# # #     for q in report_data.Quantitative:
# # #         ale = q.Annualized_Loss_Expectancy
# # #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# # #         total_ale += ale
# # #         q_data.append([
# # #             q.Threat_Agent,
# # #             f"{q.Exposure_Factor}%",
# # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # #             str(q.Annual_Rate_of_Occurrence),
# # #             f"€{ale:,.0f}",
# # #             risk_level
# # #         ])
    
# # #     story.append(create_table_with_style(q_data))
# # #     story.append(Spacer(1, 0.15*inch))
# # #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale:,.0f}</b>", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Quantitative Analysis:</b>", styles['CustomBodyBold']))
# # #     quant_insights = ai_text.get("quantitative_insights", "")
# # #     for line in _split_bullets(quant_insights):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2.2 Likelihood Analysis
# # #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# # #     story.append(Paragraph("The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# # #     for q in report_data.Quantitative:
# # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# # #     story.append(create_table_with_style(likelihood_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# # #     for q in report_data.Quantitative:
# # #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# # #         story.append(Paragraph(f"• The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2.3 Risk Mitigation and Financial Impact
# # #     story.append(Paragraph("2.3 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# # #     story.append(Paragraph("The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# # #     mitigation_data = [["Metric", "Value (€)"]]
# # #     mitigation_data.append(["ALE Before Safeguard", f"€{total_ale:,.0f}"])
# # #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# # #     mitigation_data.append(["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"])
# # #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# # #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# # #     mitigation_data.append(["ROI", f"{roi:.2f}x"])
    
# # #     story.append(create_table_with_style(mitigation_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Financial Justification:</b>", styles['CustomBodyBold']))
# # #     mitigation_just = ai_text.get("mitigation_justification", "")
# # #     for line in _split_bullets(mitigation_just):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 3. Recommendations
# # #     story.append(Paragraph("3. Recommendations", styles['CustomHeading1']))
# # #     story.append(Paragraph("Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     recs = ai_text.get("recommendations", "")
# # #     for line in _split_bullets(recs):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 4. Conclusion
# # #     story.append(Paragraph("4. Conclusion", styles['CustomHeading1']))
# # #     story.append(Paragraph(f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.", styles['CustomBody']))

# # #     doc.build(story)


# # # # --- REPORT 3: Executive Report ---
# # # def create_report_three_pdf(report_data, output_path: str, ai_text: dict):
# # #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # #                            leftMargin=1*inch, rightMargin=1*inch)
# # #     story = []
# # #     styles = get_custom_styles()

# # #     # Title
# # #     story.append(Paragraph("Executive Report", styles['CustomTitle']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 1. Executive Summary
# # #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# # #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 2. Key Findings
# # #     story.append(Paragraph("2. Key Findings", styles['CustomHeading1']))
# # #     story.append(Paragraph("The following table summarizes the most critical risks facing the organization:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     findings_data = [["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"]]
# # #     for q in report_data.Quantitative:
# # #         risk_level = _get_quantitative_risk_level(
# # #             q.Annualized_Loss_Expectancy,
# # #             report_data.Company_Quantitative_Risk_Criteria
# # #         )
# # #         findings_data.append([
# # #             q.Threat_Agent,
# # #             f"€{q.Single_Loss_Expectancy:,.0f}",
# # #             f"€{q.Annualized_Loss_Expectancy:,.0f}",
# # #             risk_level
# # #         ])
    
# # #     story.append(create_table_with_style(findings_data))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Key Risk Insights:</b>", styles['CustomBodyBold']))
# # #     key_findings = ai_text.get("key_findings", "")
# # #     for line in _split_bullets(key_findings):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 3. Financial Impact
# # #     story.append(Paragraph("3. Financial Impact", styles['CustomHeading1']))
# # #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
# # #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
# # #     story.append(Paragraph(_ensure_string(ai_text.get("financial_impact", "")), styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     story.append(Paragraph("<b>Financial Summary:</b>", styles['CustomBodyBold']))
# # #     story.append(Paragraph(f"• Current Annual Risk Exposure: €{total_ale:,.0f}", styles['CustomBullet']))
# # #     story.append(Paragraph(f"• Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}", styles['CustomBullet']))
# # #     story.append(Paragraph(f"• Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}", styles['CustomBullet']))
# # #     story.append(Paragraph(f"• Annual Savings: €{cb.Value_of_Safeguard:,.2f}", styles['CustomBullet']))
# # #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# # #     story.append(Paragraph(f"• Return on Investment: {roi:.2f}x", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 4. Key Recommendations
# # #     story.append(Paragraph("4. Key Recommendations", styles['CustomHeading1']))
# # #     story.append(Paragraph("The following strategic actions are recommended for Board approval:", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.2*inch))
    
# # #     recs = ai_text.get("key_recommendations", "")
# # #     for line in _split_bullets(recs):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# # #     story.append(Spacer(1, 0.3*inch))

# # #     # 5. Conclusion
# # #     story.append(Paragraph("5. Conclusion", styles['CustomHeading1']))
# # #     story.append(Paragraph(f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.", styles['CustomBody']))

# # #     doc.build(story)


# # # # --- REPORT 4: Risk Acceptance Form ---
# # # def create_report_four_pdf(report_data, output_path: str, ai_text: dict):
# # #     doc = SimpleDocTemplate(output_path, pagesize=landscape(A4),
# # #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# # #                            leftMargin=1*inch, rightMargin=1*inch)
# # #     story = []
# # #     styles = get_custom_styles()

# # #     # Title with underline
# # #     title_text = '<u><b>Risk Acceptance Form</b></u>'
# # #     story.append(Paragraph(title_text, styles['CustomTitle']))
# # #     story.append(Spacer(1, 0.3*inch))
    
# # #     # Header Information Table
# # #     header_data = [
# # #         ["Company Name:", report_data.Company_Info.Company_ID.strip('{}')],
# # #         ["Date Generated:", datetime.now().strftime('%d/%m/%Y')],
# # #         ["Generated By:", "CETBIX SECURITY SYSTEM"]
# # #     ]
# # #     header_table = Table(header_data, colWidths=[2*inch, 5*inch])
# # #     header_table.setStyle(TableStyle([
# # #         ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E7E6E6')),
# # #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# # #         ('ALIGN', (0, 0), (0, -1), 'LEFT'),
# # #         ('FONTNAME', (0, 0), (0, -1), 'Times-Bold'),
# # #         ('FONTNAME', (1, 0), (1, -1), 'Times-Roman'),
# # #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# # #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# # #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# # #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# # #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# # #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# # #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# # #     ]))
# # #     story.append(header_table)
# # #     story.append(Spacer(1, 0.25*inch))

# # #     # Risk Details Section
# # #     story.append(Paragraph("<b>Risk Details</b>", styles['CustomHeading2']))
# # #     story.append(Spacer(1, 0.1*inch))
    
# # #     threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
# # #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    
# # #     risk_data = [
# # #         ["Identified Risk(s):", threats],
# # #         ["Observation:", f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties."],
# # #         ["Annual Financial Impact:", f"€{total_ale:,.2f}"],
# # #         ["Duration of Acceptance:", "12 months from date of signature, unless renewed."]
# # #     ]
# # #     risk_table = Table(risk_data, colWidths=[2.5*inch, 6*inch])
# # #     risk_table.setStyle(TableStyle([
# # #         ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E7E6E6')),
# # #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# # #         ('ALIGN', (0, 0), (0, -1), 'LEFT'),
# # #         ('ALIGN', (1, 0), (1, -1), 'LEFT'),
# # #         ('FONTNAME', (0, 0), (0, -1), 'Times-Bold'),
# # #         ('FONTNAME', (1, 0), (1, -1), 'Times-Roman'),
# # #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# # #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# # #         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
# # #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# # #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# # #         ('TOPPADDING', (0, 0), (-1, -1), 8),
# # #         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
# # #     ]))
# # #     story.append(risk_table)
# # #     story.append(Spacer(1, 0.25*inch))

# # #     # Mitigation Strategy Section
# # #     story.append(Paragraph("<b>Mitigation Strategy</b>", styles['CustomHeading2']))
# # #     story.append(Spacer(1, 0.1*inch))
# # #     story.append(Paragraph("<b>Recommended Mitigation Actions:</b>", styles['CustomBodyBold']))
# # #     recs = ai_text.get("recommendations", "")
# # #     for line in _split_bullets(recs):
# # #         if line:
# # #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    
# # #     story.append(Spacer(1, 0.1*inch))
# # #     story.append(Paragraph("<b>Compensatory Controls / Work Around:</b>", styles['CustomBodyBold']))
# # #     compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
# # #     story.append(Paragraph(compensatory_text, styles['CustomBody']))
# # #     story.append(Spacer(1, 0.25*inch))

# # #     # CISO & CIO Recommendation Section
# # #     story.append(Paragraph("<b>CISO &amp; CIO Recommendation</b>", styles['CustomHeading2']))
# # #     story.append(Spacer(1, 0.1*inch))
# # #     story.append(Paragraph("Please select the recommended action:", styles['CustomBody']))
# # #     story.append(Paragraph("☐ Create New Control(s)     ☐ Avoid Risk     ☐ Fix Current Control(s)     ☐ Accept Risk     ☐ Transfer Risk", styles['CustomBody']))
# # #     story.append(Paragraph("If transferring risk, enter the party name: _________________________________________________", styles['CustomBody']))
# # #     story.append(Spacer(1, 0.15*inch))
    
# # #     # CISO/CIO Signature Table
# # #     ciso_data = [
# # #         ["Role", "Name", "Signature & Date"],
# # #         ["CISO", "", ""],
# # #         ["CIO", "", ""]
# # #     ]
# # #     ciso_table = Table(ciso_data, colWidths=[1.5*inch, 3*inch, 4*inch], rowHeights=[0.3*inch, 0.5*inch, 0.5*inch])
# # #     ciso_table.setStyle(TableStyle([
# # #         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D9D9D9')),
# # #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# # #         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
# # #         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
# # #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# # #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# # #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# # #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# # #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# # #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# # #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# # #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# # #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# # #     ]))
# # #     story.append(ciso_table)
# # #     story.append(Spacer(1, 0.25*inch))

# # #     # Management Review & Approval Section
# # #     story.append(Paragraph("<b>Management Review &amp; Approval</b>", styles['CustomHeading2']))
# # #     story.append(Spacer(1, 0.1*inch))
# # #     story.append(Paragraph("<b>Please provide your feedback on the following questions:</b>", styles['CustomBodyBold']))
# # #     story.append(Spacer(1, 0.1*inch))
    
# # #     # Questions table
# # #     questions_data = [
# # #         ["Question", "Response"],
# # #         ["Do you agree with the identified risk?\nIf NO, please explain:", ""],
# # #         ["Do you agree with the recommendations?\nIf NO, please explain:", ""],
# # #         ["Alternative mitigation options (if any):", ""]
# # #     ]
# # #     questions_table = Table(questions_data, colWidths=[3.5*inch, 5*inch], rowHeights=[0.3*inch, 0.6*inch, 0.6*inch, 0.6*inch])
# # #     questions_table.setStyle(TableStyle([
# # #         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D9D9D9')),
# # #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# # #         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
# # #         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
# # #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# # #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# # #         ('FONTSIZE', (0, 0), (-1, 0), 11),
# # #         ('FONTSIZE', (0, 1), (-1, -1), 10),
# # #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# # #         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
# # #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# # #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# # #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# # #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# # #     ]))
# # #     story.append(questions_table)
# # #     story.append(Spacer(1, 0.25*inch))

# # #     # Final Acknowledgement
# # #     story.append(Paragraph("<b>ACKNOWLEDGEMENT:</b> Signing below constitutes acknowledgement and acceptance of the risk outlined above. Please stamp this document to seal acceptance.", styles['CustomBodyBold']))
# # #     story.append(Spacer(1, 0.15*inch))
    
# # #     # Final Signature Table
# # #     sig_data = [
# # #         ["Role", "Name", "Signature & Date"],
# # #         ["Data Owner", "", ""],
# # #         ["Risk Owner", "", ""],
# # #         ["Management", "", ""]
# # #     ]
# # #     sig_table = Table(sig_data, colWidths=[1.5*inch, 3*inch, 4*inch], rowHeights=[0.3*inch, 0.5*inch, 0.5*inch, 0.5*inch])
# # #     sig_table.setStyle(TableStyle([
# # #         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D9D9D9')),
# # #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# # #         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
# # #         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
# # #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# # #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# # #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# # #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# # #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# # #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# # #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# # #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# # #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# # #     ]))
# # #     story.append(sig_table)

# # #     doc.build(story)


# # # ----------------------------


# # from reportlab.lib import colors
# # from reportlab.lib.pagesizes import letter, landscape, A4
# # from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# # from reportlab.lib.units import inch
# # from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
# # from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
# # from reportlab.pdfbase import pdfmetrics
# # from reportlab.pdfbase.ttfonts import TTFont
# # from datetime import datetime
# # import re

# # # Register Times New Roman (using reportlab's built-in Times-Roman)
# # # Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic are available by default

# # # --- Helper Functions ---
# # def _ensure_string(value) -> str:
# #     """Convert any AI response value to a clean string."""
# #     if isinstance(value, str):
# #         return value
# #     elif isinstance(value, (list, tuple)):
# #         return "• " + "\n• ".join(str(item).strip() for item in value if str(item).strip())
# #     elif isinstance(value, dict):
# #         return str(value)
# #     else:
# #         return str(value)

# # def _split_bullets(text: str):
# #     """Split a string by '•' and clean items."""
# #     if not text:
# #         return []
# #     parts = text.split("•")
# #     items = []
# #     for part in parts:
# #         cleaned = part.strip()
# #         if cleaned:
# #             items.append(cleaned)
# #     return items

# # def parse_currency_range(range_str: str) -> tuple[float, float]:
# #     """Parse currency range"""
# #     try:
# #         parts = re.findall(r'\d+\.?\d*', range_str)
# #         multiplier = 1
        
# #         if 'million' in range_str.lower():
# #             multiplier = 1_000_000
# #         elif 'billion' in range_str.lower():
# #             multiplier = 1_000_000_000
# #         elif 'thousand' in range_str.lower() or 'k' in range_str.lower():
# #             multiplier = 1_000
        
# #         if len(parts) >= 2:
# #             return (float(parts[0]) * multiplier, float(parts[1]) * multiplier)
# #         elif len(parts) == 1:
# #             if '+' in range_str:
# #                 return (float(parts[0]) * multiplier, float('inf'))
# #             else:
# #                 return (0, float(parts[0]) * multiplier)
# #         return (0.0, 0.0)
# #     except:
# #         return (0.0, 0.0)

# # def parse_percentage_range(range_str: str) -> tuple[float, float]:
# #     """Parse percentage range"""
# #     try:
# #         parts = re.findall(r'\d+\.?\d*', range_str)
# #         if len(parts) >= 2:
# #             return (float(parts[0]), float(parts[1]))
# #         elif len(parts) == 1:
# #             return (float(parts[0]), float('inf'))
# #         return (0.0, 0.0)
# #     except:
# #         return (0.0, 0.0)

# # def _get_quantitative_risk_level(ale: float, criteria) -> str:
# #     """Dynamically determine risk level"""
# #     sorted_criteria = []
# #     for range_str, level in criteria.criteria.items():
# #         lower, upper = parse_currency_range(range_str)
# #         sorted_criteria.append((lower, upper, level))
    
# #     sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
# #     for lower, upper, level in sorted_criteria:
# #         if ale >= lower:
# #             return level
    
# #     return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

# # def _get_qualitative_status(risk_pct: float, criteria) -> str:
# #     """Dynamically determine qualitative risk status"""
# #     sorted_criteria = []
# #     for range_str, status in criteria.criteria.items():
# #         lower, upper = parse_percentage_range(range_str)
# #         sorted_criteria.append((lower, upper, status))
    
# #     sorted_criteria.sort(key=lambda x: x[0])
    
# #     for lower, upper, status in sorted_criteria:
# #         if lower <= risk_pct < upper:
# #             return status
    
# #     return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

# # def _get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
# #     """Calculate qualitative risk percentage"""
# #     raw = impact * likelihood * (6 - controllability)
# #     return min(100.0, (raw / 125.0) * 100)

# # # --- Custom Styles with Times New Roman ---
# # def get_custom_styles():
# #     """Get custom styles with Times-Roman font"""
# #     styles = getSampleStyleSheet()
    
# #     # Title style
# #     styles.add(ParagraphStyle(
# #         name='CustomTitle',
# #         parent=styles['Heading1'],
# #         fontName='Times-Bold',
# #         fontSize=16,
# #         textColor=colors.black,
# #         spaceAfter=12,
# #         alignment=TA_CENTER
# #     ))
    
# #     # Heading 1
# #     styles.add(ParagraphStyle(
# #         name='CustomHeading1',
# #         parent=styles['Heading1'],
# #         fontName='Times-Bold',
# #         fontSize=14,
# #         textColor=colors.black,
# #         spaceAfter=6,
# #         spaceBefore=12,
# #         alignment=TA_LEFT
# #     ))
    
# #     # Heading 2
# #     styles.add(ParagraphStyle(
# #         name='CustomHeading2',
# #         parent=styles['Heading2'],
# #         fontName='Times-Bold',
# #         fontSize=12,
# #         textColor=colors.black,
# #         spaceAfter=4,
# #         spaceBefore=10,
# #         alignment=TA_LEFT
# #     ))
    
# #     # Normal body text
# #     styles.add(ParagraphStyle(
# #         name='CustomBody',
# #         parent=styles['Normal'],
# #         fontName='Times-Roman',
# #         fontSize=11,
# #         textColor=colors.black,
# #         alignment=TA_JUSTIFY,
# #         spaceAfter=6
# #     ))
    
# #     # Bold body text
# #     styles.add(ParagraphStyle(
# #         name='CustomBodyBold',
# #         parent=styles['Normal'],
# #         fontName='Times-Bold',
# #         fontSize=11,
# #         textColor=colors.black,
# #         alignment=TA_LEFT,
# #         spaceAfter=6
# #     ))
    
# #     # Bullet point style
# #     styles.add(ParagraphStyle(
# #         name='CustomBullet',
# #         parent=styles['Normal'],
# #         fontName='Times-Roman',
# #         fontSize=11,
# #         textColor=colors.black,
# #         leftIndent=20,
# #         bulletIndent=10,
# #         spaceAfter=4
# #     ))
    
# #     return styles

# # def create_table_with_style(data, col_widths=None):
# #     """Create a professional table with Times-Roman font"""
# #     table = Table(data, colWidths=col_widths)
# #     table.setStyle(TableStyle([
# #         # Header row
# #         ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
# #         ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
# #         ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
# #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# #         ('FONTSIZE', (0, 0), (-1, 0), 11),
# #         ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
# #         # Body rows
# #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# #         ('FONTSIZE', (0, 1), (-1, -1), 11),
# #         ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
# #         ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
# #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# #         ('TOPPADDING', (0, 1), (-1, -1), 8),
# #         ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
# #     ]))
# #     return table


# # # --- REPORT 1: Technical Risk Assessment ---
# # def create_report_one_pdf(report_data, output_path: str, ai_text: dict):
# #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# #                            leftMargin=1*inch, rightMargin=1*inch)
# #     story = []
# #     styles = get_custom_styles()

# #     # Title
# #     story.append(Paragraph("Technical Risk Assessment Report", styles['CustomTitle']))
# #     story.append(Spacer(1, 0.15*inch))

# #     # 1. Company Overview
# #     story.append(Paragraph("1. Company Overview", styles['CustomHeading1']))
# #     story.append(Paragraph(f"• Company Name: {report_data.Company_Info.Company_ID}", styles['CustomBullet']))
# #     story.append(Paragraph(f"• Asset Value: {report_data.Company_Info.Asset_Value}", styles['CustomBullet']))
# #     story.append(Paragraph(f"• Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}", styles['CustomBullet']))
    
# #     story.append(Paragraph("This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.", styles['CustomBody']))
# #     story.append(Spacer(1, 0.1*inch))

# #     # 2. Quantitative Risk Assessment
# #     story.append(Paragraph("2. Quantitative Risk Assessment", styles['CustomHeading1']))

# #     # 2.1 Risk Calculations
# #     story.append(Paragraph("2.1 Risk Calculations", styles['CustomHeading2']))
# #     story.append(Paragraph("The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:", styles['CustomBody']))
    
# #     story.append(Paragraph("• Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)", styles['CustomBullet']))
# #     story.append(Paragraph("• Annualized Loss Expectancy (ALE): ALE = SLE × ARO", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.1*inch))

# #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# #     total_ale_before = 0
# #     for q in report_data.Quantitative:
# #         ale = q.Annualized_Loss_Expectancy
# #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# #         total_ale_before += ale
# #         q_data.append([
# #             q.Threat_Agent,
# #             f"{q.Exposure_Factor}%",
# #             f"€{q.Single_Loss_Expectancy:,.0f}",
# #             str(q.Annual_Rate_of_Occurrence),
# #             f"€{ale:,.0f}",
# #             risk_level
# #         ])
    
# #     story.append(create_table_with_style(q_data))
# #     story.append(Spacer(1, 0.15*inch))
# #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale_before:,.0f}</b>", styles['CustomBody']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2.2 Likelihood
# #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# #     story.append(Paragraph("The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# #     for q in report_data.Quantitative:
# #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# #     story.append(create_table_with_style(likelihood_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# #     likelihood_text = ai_text.get("likelihood_interpretation", "")
# #     for line in _split_bullets(likelihood_text):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2.3 SLE Impact
# #     story.append(Paragraph("2.3 Immediate Cost Impact (SLE)", styles['CustomHeading2']))
# #     story.append(Paragraph("The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     sle_data = [["Threat Agent", "SLE (€)"]]
# #     for q in report_data.Quantitative:
# #         sle_data.append([q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"])
    
# #     story.append(create_table_with_style(sle_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# #     sle_text = ai_text.get("sle_interpretation", "")
# #     for line in _split_bullets(sle_text):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2.4 Mitigation Impact
# #     story.append(Paragraph("2.4 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# #     story.append(Paragraph("Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# #     mitigation_data = [["Parameter", "Value (€)"]]
# #     mitigation_data.append(["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"])
# #     mitigation_data.append(["Deductible", f"€{cb.Deductible:,.0f}"])
# #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# #     mitigation_data.append(["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"])
# #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# #     mitigation_data.append(["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"])
    
# #     story.append(create_table_with_style(mitigation_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# #     mitigation_text = ai_text.get("mitigation_interpretation", "")
# #     for line in _split_bullets(mitigation_text):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 3. Qualitative Assessment
# #     story.append(Paragraph("3. Qualitative Risk Assessment", styles['CustomHeading1']))
# #     story.append(Paragraph("The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     qual_data = [["Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"]]
# #     for qual in report_data.Qualitative:
# #         calc_pct = _get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
# #         status = _get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
# #         risk_score = qual.Impact * qual.Likelihood * qual.Controllability
# #         qual_data.append([
# #             qual.Threat,
# #             qual.Vulnerability,
# #             str(qual.Impact),
# #             str(qual.Likelihood),
# #             str(qual.Controllability),
# #             str(risk_score),
# #             status
# #         ])
    
# #     story.append(create_table_with_style(qual_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# #     qual_text = ai_text.get("qualitative_interpretation", "")
# #     for line in _split_bullets(qual_text):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 4. Risk Acceptance Criteria
# #     story.append(Paragraph("4. Risk Acceptance", styles['CustomHeading1']))
# #     story.append(Spacer(1, 0.1*inch))
    
# #     story.append(Paragraph("4.1 Qualitative Risk Acceptance", styles['CustomHeading2']))
# #     story.append(Paragraph("The company's qualitative risk acceptance criteria are defined as follows:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.1*inch))
    
# #     qual_criteria_data = [["Risk Percentage", "Acceptance Level"]]
# #     for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
# #         qual_criteria_data.append([range_str, status])
# #     story.append(create_table_with_style(qual_criteria_data))
# #     story.append(Spacer(1, 0.3*inch))
    
# #     story.append(Paragraph("4.2 Quantitative Business Impact", styles['CustomHeading2']))
# #     story.append(Paragraph("The company's quantitative risk criteria based on business impact are:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.1*inch))
    
# #     quant_criteria_data = [["Business Impact (€)", "Risk Level"]]
# #     for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
# #         quant_criteria_data.append([range_str, level])
# #     story.append(create_table_with_style(quant_criteria_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# #     risk_level = _get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)
# #     story.append(Paragraph(f"• Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{risk_level}' risk category.", styles['CustomBullet']))
    
# #     # Use AI-generated risk acceptance statement
# #     risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
# #     story.append(Paragraph(risk_acceptance_text, styles['CustomBody']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 5. Expected Losses Over 5 Years
# #     story.append(Paragraph("5. Expected Losses Over 5-Year Horizon", styles['CustomHeading1']))
# #     story.append(Paragraph("The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Analysis:</b>", styles['CustomBodyBold']))
# #     five_year_text = ai_text.get("five_year_projection", "")
# #     for line in _split_bullets(five_year_text):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 6. Summary and Recommendations
# #     story.append(Paragraph("6. Summary and Recommendations", styles['CustomHeading1']))
# #     story.append(Spacer(1, 0.1*inch))
    
# #     sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
# #     story.append(Paragraph("<b>Highest Priority Risks:</b>", styles['CustomBodyBold']))
# #     for threat in sorted_threats[:3]:
# #         risk_level = _get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
# #         story.append(Paragraph(f"• {threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Key Recommendations:</b>", styles['CustomBodyBold']))
# #     story.append(Paragraph(f"• Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.", styles['CustomBullet']))
    
# #     # Add AI-generated specific recommendations
# #     key_recs_text = ai_text.get("key_recommendations", "")
# #     for line in _split_bullets(key_recs_text):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))

# #     doc.build(story)


# # # --- REPORT 2: Professional Analysis Report ---
# # def create_report_two_pdf(report_data, output_path: str, ai_text: dict):
# #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# #                            leftMargin=1*inch, rightMargin=1*inch)
# #     story = []
# #     styles = get_custom_styles()

# #     # Title
# #     story.append(Paragraph("Professional Analysis Report", styles['CustomTitle']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 1. Executive Summary
# #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2. Risk Findings and Insights
# #     story.append(Paragraph("2. Risk Findings and Insights", styles['CustomHeading1']))
# #     story.append(Spacer(1, 0.1*inch))

# #     # 2.1 Quantitative Risk Assessment
# #     story.append(Paragraph("2.1 Quantitative Risk Assessment", styles['CustomHeading2']))
# #     story.append(Paragraph("The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
# #     total_ale = 0
# #     for q in report_data.Quantitative:
# #         ale = q.Annualized_Loss_Expectancy
# #         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
# #         total_ale += ale
# #         q_data.append([
# #             q.Threat_Agent,
# #             f"{q.Exposure_Factor}%",
# #             f"€{q.Single_Loss_Expectancy:,.0f}",
# #             str(q.Annual_Rate_of_Occurrence),
# #             f"€{ale:,.0f}",
# #             risk_level
# #         ])
    
# #     story.append(create_table_with_style(q_data))
# #     story.append(Spacer(1, 0.15*inch))
# #     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale:,.0f}</b>", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Quantitative Analysis:</b>", styles['CustomBodyBold']))
# #     quant_insights = ai_text.get("quantitative_insights", "")
# #     for line in _split_bullets(quant_insights):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2.2 Likelihood Analysis
# #     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
# #     story.append(Paragraph("The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
# #     for q in report_data.Quantitative:
# #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# #         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
# #     story.append(create_table_with_style(likelihood_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
# #     for q in report_data.Quantitative:
# #         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
# #         story.append(Paragraph(f"• The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2.3 Risk Mitigation and Financial Impact
# #     story.append(Paragraph("2.3 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
# #     story.append(Paragraph("The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
# #     mitigation_data = [["Metric", "Value (€)"]]
# #     mitigation_data.append(["ALE Before Safeguard", f"€{total_ale:,.0f}"])
# #     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
# #     mitigation_data.append(["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"])
# #     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
# #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# #     mitigation_data.append(["ROI", f"{roi:.2f}x"])
    
# #     story.append(create_table_with_style(mitigation_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Financial Justification:</b>", styles['CustomBodyBold']))
# #     mitigation_just = ai_text.get("mitigation_justification", "")
# #     for line in _split_bullets(mitigation_just):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 3. Recommendations
# #     story.append(Paragraph("3. Recommendations", styles['CustomHeading1']))
# #     story.append(Paragraph("Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     recs = ai_text.get("recommendations", "")
# #     for line in _split_bullets(recs):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 4. Conclusion
# #     story.append(Paragraph("4. Conclusion", styles['CustomHeading1']))
# #     story.append(Paragraph(f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.", styles['CustomBody']))

# #     doc.build(story)


# # # --- REPORT 3: Executive Report ---
# # def create_report_three_pdf(report_data, output_path: str, ai_text: dict):
# #     doc = SimpleDocTemplate(output_path, pagesize=letter,
# #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# #                            leftMargin=1*inch, rightMargin=1*inch)
# #     story = []
# #     styles = get_custom_styles()

# #     # Title
# #     story.append(Paragraph("Executive Report", styles['CustomTitle']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 1. Executive Summary
# #     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
# #     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 2. Key Findings
# #     story.append(Paragraph("2. Key Findings", styles['CustomHeading1']))
# #     story.append(Paragraph("The following table summarizes the most critical risks facing the organization:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     findings_data = [["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"]]
# #     for q in report_data.Quantitative:
# #         risk_level = _get_quantitative_risk_level(
# #             q.Annualized_Loss_Expectancy,
# #             report_data.Company_Quantitative_Risk_Criteria
# #         )
# #         findings_data.append([
# #             q.Threat_Agent,
# #             f"€{q.Single_Loss_Expectancy:,.0f}",
# #             f"€{q.Annualized_Loss_Expectancy:,.0f}",
# #             risk_level
# #         ])
    
# #     story.append(create_table_with_style(findings_data))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Key Risk Insights:</b>", styles['CustomBodyBold']))
# #     key_findings = ai_text.get("key_findings", "")
# #     for line in _split_bullets(key_findings):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 3. Financial Impact
# #     story.append(Paragraph("3. Financial Impact", styles['CustomHeading1']))
# #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
# #     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
# #     story.append(Paragraph(_ensure_string(ai_text.get("financial_impact", "")), styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     story.append(Paragraph("<b>Financial Summary:</b>", styles['CustomBodyBold']))
# #     story.append(Paragraph(f"• Current Annual Risk Exposure: €{total_ale:,.0f}", styles['CustomBullet']))
# #     story.append(Paragraph(f"• Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}", styles['CustomBullet']))
# #     story.append(Paragraph(f"• Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}", styles['CustomBullet']))
# #     story.append(Paragraph(f"• Annual Savings: €{cb.Value_of_Safeguard:,.2f}", styles['CustomBullet']))
# #     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
# #     story.append(Paragraph(f"• Return on Investment: {roi:.2f}x", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 4. Key Recommendations
# #     story.append(Paragraph("4. Key Recommendations", styles['CustomHeading1']))
# #     story.append(Paragraph("The following strategic actions are recommended for Board approval:", styles['CustomBody']))
# #     story.append(Spacer(1, 0.2*inch))
    
# #     recs = ai_text.get("key_recommendations", "")
# #     for line in _split_bullets(recs):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
# #     story.append(Spacer(1, 0.3*inch))

# #     # 5. Conclusion
# #     story.append(Paragraph("5. Conclusion", styles['CustomHeading1']))
# #     story.append(Paragraph(f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.", styles['CustomBody']))

# #     doc.build(story)


# # # --- REPORT 4: Risk Acceptance Form ---
# # def create_report_four_pdf(report_data, output_path: str, ai_text: dict):
# #     doc = SimpleDocTemplate(output_path, pagesize=landscape(A4),
# #                            topMargin=0.75*inch, bottomMargin=0.75*inch,
# #                            leftMargin=1*inch, rightMargin=1*inch)
# #     story = []
# #     styles = get_custom_styles()

# #     # Title with underline
# #     title_text = '<u><b>Risk Acceptance Form</b></u>'
# #     story.append(Paragraph(title_text, styles['CustomTitle']))
# #     story.append(Spacer(1, 0.3*inch))
    
# #     # Header Information Table
# #     header_data = [
# #         ["Company Name:", report_data.Company_Info.Company_ID.strip('{}')],
# #         ["Date Generated:", datetime.now().strftime('%d/%m/%Y')],
# #         ["Generated By:", "CETBIX SECURITY SYSTEM"]
# #     ]
# #     header_table = Table(header_data, colWidths=[2*inch, 5*inch])
# #     header_table.setStyle(TableStyle([
# #         ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E7E6E6')),
# #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# #         ('ALIGN', (0, 0), (0, -1), 'LEFT'),
# #         ('FONTNAME', (0, 0), (0, -1), 'Times-Bold'),
# #         ('FONTNAME', (1, 0), (1, -1), 'Times-Roman'),
# #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# #     ]))
# #     story.append(header_table)
# #     story.append(Spacer(1, 0.25*inch))

# #     # Risk Details Section
# #     story.append(Paragraph("<b>Risk Details</b>", styles['CustomHeading2']))
# #     story.append(Spacer(1, 0.1*inch))
    
# #     threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
# #     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    
# #     risk_data = [
# #         ["Identified Risk(s):", threats],
# #         ["Observation:", f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties."],
# #         ["Annual Financial Impact:", f"€{total_ale:,.2f}"],
# #         ["Duration of Acceptance:", "12 months from date of signature, unless renewed."]
# #     ]
# #     risk_table = Table(risk_data, colWidths=[2.5*inch, 6*inch])
# #     risk_table.setStyle(TableStyle([
# #         ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#E7E6E6')),
# #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# #         ('ALIGN', (0, 0), (0, -1), 'LEFT'),
# #         ('ALIGN', (1, 0), (1, -1), 'LEFT'),
# #         ('FONTNAME', (0, 0), (0, -1), 'Times-Bold'),
# #         ('FONTNAME', (1, 0), (1, -1), 'Times-Roman'),
# #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# #         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
# #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# #         ('TOPPADDING', (0, 0), (-1, -1), 8),
# #         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
# #     ]))
# #     story.append(risk_table)
# #     story.append(Spacer(1, 0.25*inch))

# #     # Mitigation Strategy Section
# #     story.append(Paragraph("<b>Mitigation Strategy</b>", styles['CustomHeading2']))
# #     story.append(Spacer(1, 0.1*inch))
# #     story.append(Paragraph("<b>Recommended Mitigation Actions:</b>", styles['CustomBodyBold']))
# #     recs = ai_text.get("recommendations", "")
# #     for line in _split_bullets(recs):
# #         if line:
# #             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    
# #     story.append(Spacer(1, 0.1*inch))
# #     story.append(Paragraph("<b>Compensatory Controls / Work Around:</b>", styles['CustomBodyBold']))
# #     compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
# #     story.append(Paragraph(compensatory_text, styles['CustomBody']))
# #     story.append(Spacer(1, 0.25*inch))

# #     # CISO & CIO Recommendation Section
# #     story.append(Paragraph("<b>CISO &amp; CIO Recommendation</b>", styles['CustomHeading2']))
# #     story.append(Spacer(1, 0.1*inch))
# #     story.append(Paragraph("Please select the recommended action:", styles['CustomBody']))
# #     story.append(Paragraph("☐ Create New Control(s)     ☐ Avoid Risk     ☐ Fix Current Control(s)     ☐ Accept Risk     ☐ Transfer Risk", styles['CustomBody']))
# #     story.append(Paragraph("If transferring risk, enter the party name: _________________________________________________", styles['CustomBody']))
# #     story.append(Spacer(1, 0.15*inch))
    
# #     # CISO/CIO Signature Table
# #     ciso_data = [
# #         ["Role", "Name", "Signature", "Date"],
# #         ["CISO", "", "", ""],
# #         ["CIO", "", "", ""]
# #     ]
# #     ciso_table = Table(ciso_data, colWidths=[1.2*inch, 2.5*inch, 2.5*inch, 1.5*inch], rowHeights=[0.3*inch, 0.5*inch, 0.5*inch])
# #     ciso_table.setStyle(TableStyle([
# #         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D9D9D9')),
# #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# #         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
# #         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
# #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# #     ]))
# #     story.append(ciso_table)
# #     story.append(Spacer(1, 0.25*inch))

# #     # Management Review & Approval Section
# #     story.append(Paragraph("<b>Management Review &amp; Approval</b>", styles['CustomHeading2']))
# #     story.append(Spacer(1, 0.1*inch))
# #     story.append(Paragraph("<b>Please provide your feedback on the following questions:</b>", styles['CustomBodyBold']))
# #     story.append(Spacer(1, 0.1*inch))
    
# #     # Questions table
# #     questions_data = [
# #         ["Question", "Response"],
# #         ["Do you agree with the identified risk?\nIf NO, please explain:", ""],
# #         ["Do you agree with the recommendations?\nIf NO, please explain:", ""],
# #         ["Alternative mitigation options (if any):", ""]
# #     ]
# #     questions_table = Table(questions_data, colWidths=[3.5*inch, 5*inch], rowHeights=[0.3*inch, 0.6*inch, 0.6*inch, 0.6*inch])
# #     questions_table.setStyle(TableStyle([
# #         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D9D9D9')),
# #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# #         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
# #         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
# #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# #         ('FONTSIZE', (0, 0), (-1, 0), 11),
# #         ('FONTSIZE', (0, 1), (-1, -1), 10),
# #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# #         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
# #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# #     ]))
# #     story.append(questions_table)
# #     story.append(Spacer(1, 0.25*inch))

# #     # Final Acknowledgement
# #     story.append(Paragraph("<b>ACKNOWLEDGEMENT:</b> Signing below constitutes acknowledgement and acceptance of the risk outlined above. Please stamp this document to seal acceptance.", styles['CustomBodyBold']))
# #     story.append(Spacer(1, 0.15*inch))
    
# #     # Final Signature Table
# #     sig_data = [
# #         ["Role", "Name", "Signature", "Date"],
# #         ["Data Owner", "", "", ""],
# #         ["Risk Owner", "", "", ""],
# #         ["Management", "", "", ""]
# #     ]
# #     sig_table = Table(sig_data, colWidths=[1.2*inch, 2.5*inch, 2.5*inch, 1.5*inch], rowHeights=[0.3*inch, 0.5*inch, 0.5*inch, 0.5*inch])
# #     sig_table.setStyle(TableStyle([
# #         ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#D9D9D9')),
# #         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
# #         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
# #         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
# #         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
# #         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
# #         ('FONTSIZE', (0, 0), (-1, -1), 11),
# #         ('GRID', (0, 0), (-1, -1), 1, colors.black),
# #         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
# #         ('LEFTPADDING', (0, 0), (-1, -1), 8),
# #         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
# #         ('TOPPADDING', (0, 0), (-1, -1), 6),
# #         ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
# #     ]))
# #     story.append(sig_table)

# #     doc.build(story)

# # -----------------------------

# from reportlab.lib import colors
# from reportlab.lib.pagesizes import letter, landscape, A4
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.units import inch
# from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
# from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
# from reportlab.pdfbase import pdfmetrics
# from reportlab.pdfbase.ttfonts import TTFont
# from datetime import datetime
# import re

# # Register Times New Roman (using reportlab's built-in Times-Roman)
# # Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic are available by default

# # --- Helper Functions ---
# def _ensure_string(value) -> str:
#     """Convert any AI response value to a clean string."""
#     if isinstance(value, str):
#         return value
#     elif isinstance(value, (list, tuple)):
#         return "• " + "\n• ".join(str(item).strip() for item in value if str(item).strip())
#     elif isinstance(value, dict):
#         return str(value)
#     else:
#         return str(value)

# def _split_bullets(text: str):
#     """Split a string by '•' and clean items."""
#     if not text:
#         return []
#     parts = text.split("•")
#     items = []
#     for part in parts:
#         cleaned = part.strip()
#         if cleaned:
#             items.append(cleaned)
#     return items

# def parse_currency_range(range_str: str) -> tuple[float, float]:
#     """Parse currency range"""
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

# def parse_percentage_range(range_str: str) -> tuple[float, float]:
#     """Parse percentage range"""
#     try:
#         parts = re.findall(r'\d+\.?\d*', range_str)
#         if len(parts) >= 2:
#             return (float(parts[0]), float(parts[1]))
#         elif len(parts) == 1:
#             return (float(parts[0]), float('inf'))
#         return (0.0, 0.0)
#     except:
#         return (0.0, 0.0)

# def _get_quantitative_risk_level(ale: float, criteria) -> str:
#     """Dynamically determine risk level"""
#     sorted_criteria = []
#     for range_str, level in criteria.criteria.items():
#         lower, upper = parse_currency_range(range_str)
#         sorted_criteria.append((lower, upper, level))
    
#     sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
#     for lower, upper, level in sorted_criteria:
#         if ale >= lower:
#             return level
    
#     return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

# def _get_qualitative_status(risk_pct: float, criteria) -> str:
#     """Dynamically determine qualitative risk status"""
#     sorted_criteria = []
#     for range_str, status in criteria.criteria.items():
#         lower, upper = parse_percentage_range(range_str)
#         sorted_criteria.append((lower, upper, status))
    
#     sorted_criteria.sort(key=lambda x: x[0])
    
#     for lower, upper, status in sorted_criteria:
#         if lower <= risk_pct < upper:
#             return status
    
#     return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

# def _get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
#     """Calculate qualitative risk percentage"""
#     raw = impact * likelihood * (6 - controllability)
#     return min(100.0, (raw / 125.0) * 100)

# # --- Custom Styles with Times New Roman ---
# def get_custom_styles():
#     """Get custom styles with Times-Roman font"""
#     styles = getSampleStyleSheet()
    
#     # Title style
#     styles.add(ParagraphStyle(
#         name='CustomTitle',
#         parent=styles['Heading1'],
#         fontName='Times-Bold',
#         fontSize=16,
#         textColor=colors.black,
#         spaceAfter=12,
#         alignment=TA_CENTER
#     ))
    
#     # Heading 1
#     styles.add(ParagraphStyle(
#         name='CustomHeading1',
#         parent=styles['Heading1'],
#         fontName='Times-Bold',
#         fontSize=14,
#         textColor=colors.black,
#         spaceAfter=6,
#         spaceBefore=12,
#         alignment=TA_LEFT
#     ))
    
#     # Heading 2
#     styles.add(ParagraphStyle(
#         name='CustomHeading2',
#         parent=styles['Heading2'],
#         fontName='Times-Bold',
#         fontSize=12,
#         textColor=colors.black,
#         spaceAfter=4,
#         spaceBefore=10,
#         alignment=TA_LEFT
#     ))
    
#     # Normal body text
#     styles.add(ParagraphStyle(
#         name='CustomBody',
#         parent=styles['Normal'],
#         fontName='Times-Roman',
#         fontSize=11,
#         textColor=colors.black,
#         alignment=TA_JUSTIFY,
#         spaceAfter=6
#     ))
    
#     # Bold body text
#     styles.add(ParagraphStyle(
#         name='CustomBodyBold',
#         parent=styles['Normal'],
#         fontName='Times-Bold',
#         fontSize=11,
#         textColor=colors.black,
#         alignment=TA_LEFT,
#         spaceAfter=6
#     ))
    
#     # Bullet point style
#     styles.add(ParagraphStyle(
#         name='CustomBullet',
#         parent=styles['Normal'],
#         fontName='Times-Roman',
#         fontSize=11,
#         textColor=colors.black,
#         leftIndent=20,
#         bulletIndent=10,
#         spaceAfter=4
#     ))
    
#     return styles

# def create_table_with_style(data, col_widths=None):
#     """Create a professional table with Times-Roman font"""
#     table = Table(data, colWidths=col_widths)
#     table.setStyle(TableStyle([
#         # Header row
#         ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
#         ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
#         ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
#         ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
#         ('FONTSIZE', (0, 0), (-1, 0), 11),
#         ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
#         # Body rows
#         ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
#         ('FONTSIZE', (0, 1), (-1, -1), 11),
#         ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
#         ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('TOPPADDING', (0, 1), (-1, -1), 8),
#         ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
#     ]))
#     return table


# # --- REPORT 1: Technical Risk Assessment ---
# def create_report_one_pdf(report_data, output_path: str, ai_text: dict):
#     doc = SimpleDocTemplate(output_path, pagesize=letter,
#                            topMargin=0.75*inch, bottomMargin=0.75*inch,
#                            leftMargin=1*inch, rightMargin=1*inch)
#     story = []
#     styles = get_custom_styles()

#     # Title
#     story.append(Paragraph("Technical Risk Assessment Report", styles['CustomTitle']))
#     story.append(Spacer(1, 0.15*inch))

#     # 1. Company Overview
#     story.append(Paragraph("1. Company Overview", styles['CustomHeading1']))
#     story.append(Paragraph(f"• Company Name: {report_data.Company_Info.Company_ID}", styles['CustomBullet']))
#     story.append(Paragraph(f"• Asset Value: {report_data.Company_Info.Asset_Value}", styles['CustomBullet']))
#     story.append(Paragraph(f"• Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}", styles['CustomBullet']))
    
#     story.append(Paragraph("This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.", styles['CustomBody']))
#     story.append(Spacer(1, 0.1*inch))

#     # 2. Quantitative Risk Assessment
#     story.append(Paragraph("2. Quantitative Risk Assessment", styles['CustomHeading1']))

#     # 2.1 Risk Calculations
#     story.append(Paragraph("2.1 Risk Calculations", styles['CustomHeading2']))
#     story.append(Paragraph("The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:", styles['CustomBody']))
    
#     story.append(Paragraph("• Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)", styles['CustomBullet']))
#     story.append(Paragraph("• Annualized Loss Expectancy (ALE): ALE = SLE × ARO", styles['CustomBullet']))
#     story.append(Spacer(1, 0.1*inch))

#     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
#     total_ale_before = 0
#     for q in report_data.Quantitative:
#         ale = q.Annualized_Loss_Expectancy
#         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
#         total_ale_before += ale
#         q_data.append([
#             q.Threat_Agent,
#             f"{q.Exposure_Factor}%",
#             f"€{q.Single_Loss_Expectancy:,.0f}",
#             str(q.Annual_Rate_of_Occurrence),
#             f"€{ale:,.0f}",
#             risk_level
#         ])
    
#     story.append(create_table_with_style(q_data))
#     story.append(Spacer(1, 0.15*inch))
#     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale_before:,.0f}</b>", styles['CustomBody']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2.2 Likelihood
#     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
#     story.append(Paragraph("The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
#     for q in report_data.Quantitative:
#         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
#         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
#     story.append(create_table_with_style(likelihood_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
#     likelihood_text = ai_text.get("likelihood_interpretation", "")
#     for line in _split_bullets(likelihood_text):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2.3 SLE Impact
#     story.append(Paragraph("2.3 Immediate Cost Impact (SLE)", styles['CustomHeading2']))
#     story.append(Paragraph("The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     sle_data = [["Threat Agent", "SLE (€)"]]
#     for q in report_data.Quantitative:
#         sle_data.append([q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"])
    
#     story.append(create_table_with_style(sle_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
#     sle_text = ai_text.get("sle_interpretation", "")
#     for line in _split_bullets(sle_text):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2.4 Mitigation Impact
#     story.append(Paragraph("2.4 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
#     story.append(Paragraph("Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     mitigation_data = [["Parameter", "Value (€)"]]
#     mitigation_data.append(["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"])
#     mitigation_data.append(["Deductible", f"€{cb.Deductible:,.0f}"])
#     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
#     mitigation_data.append(["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"])
#     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
#     mitigation_data.append(["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"])
    
#     story.append(create_table_with_style(mitigation_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
#     mitigation_text = ai_text.get("mitigation_interpretation", "")
#     for line in _split_bullets(mitigation_text):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 3. Qualitative Assessment
#     story.append(Paragraph("3. Qualitative Risk Assessment", styles['CustomHeading1']))
#     story.append(Paragraph("The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     qual_data = [["Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"]]
#     for qual in report_data.Qualitative:
#         calc_pct = _get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
#         status = _get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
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
    
#     story.append(create_table_with_style(qual_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
#     qual_text = ai_text.get("qualitative_interpretation", "")
#     for line in _split_bullets(qual_text):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 4. Risk Acceptance Criteria
#     story.append(Paragraph("4. Risk Acceptance", styles['CustomHeading1']))
#     story.append(Spacer(1, 0.1*inch))
    
#     story.append(Paragraph("4.1 Qualitative Risk Acceptance", styles['CustomHeading2']))
#     story.append(Paragraph("The company's qualitative risk acceptance criteria are defined as follows:", styles['CustomBody']))
#     story.append(Spacer(1, 0.1*inch))
    
#     qual_criteria_data = [["Risk Percentage", "Acceptance Level"]]
#     for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
#         qual_criteria_data.append([range_str, status])
#     story.append(create_table_with_style(qual_criteria_data))
#     story.append(Spacer(1, 0.3*inch))
    
#     story.append(Paragraph("4.2 Quantitative Business Impact", styles['CustomHeading2']))
#     story.append(Paragraph("The company's quantitative risk criteria based on business impact are:", styles['CustomBody']))
#     story.append(Spacer(1, 0.1*inch))
    
#     quant_criteria_data = [["Business Impact (€)", "Risk Level"]]
#     for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
#         quant_criteria_data.append([range_str, level])
#     story.append(create_table_with_style(quant_criteria_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
#     risk_level = _get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)
#     story.append(Paragraph(f"• Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{risk_level}' risk category.", styles['CustomBullet']))
    
#     # Use AI-generated risk acceptance statement
#     risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
#     story.append(Paragraph(risk_acceptance_text, styles['CustomBody']))
#     story.append(Spacer(1, 0.3*inch))

#     # 5. Expected Losses Over 5 Years
#     story.append(Paragraph("5. Expected Losses Over 5-Year Horizon", styles['CustomHeading1']))
#     story.append(Paragraph("The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Analysis:</b>", styles['CustomBodyBold']))
#     five_year_text = ai_text.get("five_year_projection", "")
#     for line in _split_bullets(five_year_text):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 6. Summary and Recommendations
#     story.append(Paragraph("6. Summary and Recommendations", styles['CustomHeading1']))
#     story.append(Spacer(1, 0.1*inch))
    
#     sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
#     story.append(Paragraph("<b>Highest Priority Risks:</b>", styles['CustomBodyBold']))
#     for threat in sorted_threats[:3]:
#         risk_level = _get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
#         story.append(Paragraph(f"• {threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Key Recommendations:</b>", styles['CustomBodyBold']))
#     story.append(Paragraph(f"• Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.", styles['CustomBullet']))
    
#     # Add AI-generated specific recommendations
#     key_recs_text = ai_text.get("key_recommendations", "")
#     for line in _split_bullets(key_recs_text):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))

#     doc.build(story)


# # --- REPORT 2: Professional Analysis Report ---
# def create_report_two_pdf(report_data, output_path: str, ai_text: dict):
#     doc = SimpleDocTemplate(output_path, pagesize=letter,
#                            topMargin=0.75*inch, bottomMargin=0.75*inch,
#                            leftMargin=1*inch, rightMargin=1*inch)
#     story = []
#     styles = get_custom_styles()

#     # Title
#     story.append(Paragraph("Professional Analysis Report", styles['CustomTitle']))
#     story.append(Spacer(1, 0.3*inch))

#     # 1. Executive Summary
#     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
#     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2. Risk Findings and Insights
#     story.append(Paragraph("2. Risk Findings and Insights", styles['CustomHeading1']))
#     story.append(Spacer(1, 0.1*inch))

#     # 2.1 Quantitative Risk Assessment
#     story.append(Paragraph("2.1 Quantitative Risk Assessment", styles['CustomHeading2']))
#     story.append(Paragraph("The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
#     total_ale = 0
#     for q in report_data.Quantitative:
#         ale = q.Annualized_Loss_Expectancy
#         risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
#         total_ale += ale
#         q_data.append([
#             q.Threat_Agent,
#             f"{q.Exposure_Factor}%",
#             f"€{q.Single_Loss_Expectancy:,.0f}",
#             str(q.Annual_Rate_of_Occurrence),
#             f"€{ale:,.0f}",
#             risk_level
#         ])
    
#     story.append(create_table_with_style(q_data))
#     story.append(Spacer(1, 0.15*inch))
#     story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale:,.0f}</b>", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Quantitative Analysis:</b>", styles['CustomBodyBold']))
#     quant_insights = ai_text.get("quantitative_insights", "")
#     for line in _split_bullets(quant_insights):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2.2 Likelihood Analysis
#     story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
#     story.append(Paragraph("The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
#     for q in report_data.Quantitative:
#         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
#         likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
#     story.append(create_table_with_style(likelihood_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
#     for q in report_data.Quantitative:
#         likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
#         story.append(Paragraph(f"• The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2.3 Risk Mitigation and Financial Impact
#     story.append(Paragraph("2.3 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
#     story.append(Paragraph("The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
#     mitigation_data = [["Metric", "Value (€)"]]
#     mitigation_data.append(["ALE Before Safeguard", f"€{total_ale:,.0f}"])
#     mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
#     mitigation_data.append(["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"])
#     mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
#     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
#     mitigation_data.append(["ROI", f"{roi:.2f}x"])
    
#     story.append(create_table_with_style(mitigation_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Financial Justification:</b>", styles['CustomBodyBold']))
#     mitigation_just = ai_text.get("mitigation_justification", "")
#     for line in _split_bullets(mitigation_just):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 3. Recommendations
#     story.append(Paragraph("3. Recommendations", styles['CustomHeading1']))
#     story.append(Paragraph("Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     recs = ai_text.get("recommendations", "")
#     for line in _split_bullets(recs):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 4. Conclusion
#     story.append(Paragraph("4. Conclusion", styles['CustomHeading1']))
#     story.append(Paragraph(f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.", styles['CustomBody']))

#     doc.build(story)


# # --- REPORT 3: Executive Report ---
# def create_report_three_pdf(report_data, output_path: str, ai_text: dict):
#     doc = SimpleDocTemplate(output_path, pagesize=letter,
#                            topMargin=0.75*inch, bottomMargin=0.75*inch,
#                            leftMargin=1*inch, rightMargin=1*inch)
#     story = []
#     styles = get_custom_styles()

#     # Title
#     story.append(Paragraph("Executive Report", styles['CustomTitle']))
#     story.append(Spacer(1, 0.3*inch))

#     # 1. Executive Summary
#     story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
#     story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
#     story.append(Spacer(1, 0.3*inch))

#     # 2. Key Findings
#     story.append(Paragraph("2. Key Findings", styles['CustomHeading1']))
#     story.append(Paragraph("The following table summarizes the most critical risks facing the organization:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     findings_data = [["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"]]
#     for q in report_data.Quantitative:
#         risk_level = _get_quantitative_risk_level(
#             q.Annualized_Loss_Expectancy,
#             report_data.Company_Quantitative_Risk_Criteria
#         )
#         findings_data.append([
#             q.Threat_Agent,
#             f"€{q.Single_Loss_Expectancy:,.0f}",
#             f"€{q.Annualized_Loss_Expectancy:,.0f}",
#             risk_level
#         ])
    
#     story.append(create_table_with_style(findings_data))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Key Risk Insights:</b>", styles['CustomBodyBold']))
#     key_findings = ai_text.get("key_findings", "")
#     for line in _split_bullets(key_findings):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 3. Financial Impact
#     story.append(Paragraph("3. Financial Impact", styles['CustomHeading1']))
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
#     cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
#     story.append(Paragraph(_ensure_string(ai_text.get("financial_impact", "")), styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     story.append(Paragraph("<b>Financial Summary:</b>", styles['CustomBodyBold']))
#     story.append(Paragraph(f"• Current Annual Risk Exposure: €{total_ale:,.0f}", styles['CustomBullet']))
#     story.append(Paragraph(f"• Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}", styles['CustomBullet']))
#     story.append(Paragraph(f"• Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}", styles['CustomBullet']))
#     story.append(Paragraph(f"• Annual Savings: €{cb.Value_of_Safeguard:,.2f}", styles['CustomBullet']))
#     roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
#     story.append(Paragraph(f"• Return on Investment: {roi:.2f}x", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 4. Key Recommendations
#     story.append(Paragraph("4. Key Recommendations", styles['CustomHeading1']))
#     story.append(Paragraph("The following strategic actions are recommended for Board approval:", styles['CustomBody']))
#     story.append(Spacer(1, 0.2*inch))
    
#     recs = ai_text.get("key_recommendations", "")
#     for line in _split_bullets(recs):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
#     story.append(Spacer(1, 0.3*inch))

#     # 5. Conclusion
#     story.append(Paragraph("5. Conclusion", styles['CustomHeading1']))
#     story.append(Paragraph(f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.", styles['CustomBody']))

#     doc.build(story)


# # --- REPORT 4: Risk Acceptance Form ---
# def create_report_four_pdf(report_data, output_path: str, ai_text: dict):
#     doc = SimpleDocTemplate(output_path, pagesize=landscape(A4),
#                            topMargin=0.75*inch, bottomMargin=0.75*inch,
#                            leftMargin=1*inch, rightMargin=1*inch)
#     story = []
#     styles = get_custom_styles()

#     # Title with underline
#     title_text = '<u><b>Risk Acceptance Form</b></u>'
#     story.append(Paragraph(title_text, styles['CustomTitle']))
#     story.append(Spacer(1, 0.3*inch))

#     # Header Information Table
#     header_data = [
#         [Paragraph("<b>Company Name:</b>", styles['CustomBodyBold']), 
#          Paragraph(report_data.Company_Info.Company_ID.strip('{}'), styles['CustomBody'])],
#         [Paragraph("<b>Date Generated:</b>", styles['CustomBodyBold']), 
#          Paragraph(datetime.now().strftime('%d/%m/%Y'), styles['CustomBody'])],
#         [Paragraph("<b>Generated By:</b>", styles['CustomBodyBold']), 
#          Paragraph("CETBIX SECURITY SYSTEM", styles['CustomBody'])]
#     ]
#     header_table = Table(header_data, colWidths=[2*inch, 6*inch])
#     header_table.setStyle(TableStyle([
#         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
#         ('ALIGN', (0, 0), (0, -1), 'LEFT'),
#         ('ALIGN', (1, 0), (1, -1), 'LEFT'),
#         ('FONTSIZE', (0, 0), (-1, -1), 11),
#         ('GRID', (0, 0), (-1, -1), 1, colors.black),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('LEFTPADDING', (0, 0), (-1, -1), 8),
#         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
#         ('TOPPADDING', (0, 0), (-1, -1), 8),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
#     ]))
#     story.append(header_table)
#     story.append(Spacer(1, 0.2*inch))

#     # Risk Details Section
#     story.append(Paragraph("<b>Risk Details</b>", styles['CustomHeading2']))
#     story.append(Spacer(1, 0.1*inch))
    
#     threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
#     total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    
#     # Use Paragraph objects for proper text wrapping
#     risk_data = [
#         [Paragraph("<b>Identified Risk(s):</b>", styles['CustomBodyBold']), 
#          Paragraph(threats, styles['CustomBody'])],
#         [Paragraph("<b>Observation:</b>", styles['CustomBodyBold']), 
#          Paragraph(f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties.", styles['CustomBody'])],
#         [Paragraph("<b>Annual Financial Impact:</b>", styles['CustomBodyBold']), 
#          Paragraph(f"€{total_ale:,.2f}", styles['CustomBody'])],
#         [Paragraph("<b>Duration of Acceptance:</b>", styles['CustomBodyBold']), 
#          Paragraph("12 months from date of signature, unless renewed.", styles['CustomBody'])]
#     ]
#     risk_table = Table(risk_data, colWidths=[2.2*inch, 6*inch])
#     risk_table.setStyle(TableStyle([
#         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
#         ('ALIGN', (0, 0), (0, -1), 'LEFT'),
#         ('ALIGN', (1, 0), (1, -1), 'LEFT'),
#         ('FONTSIZE', (0, 0), (-1, -1), 11),
#         ('GRID', (0, 0), (-1, -1), 1, colors.black),
#         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#         ('LEFTPADDING', (0, 0), (-1, -1), 8),
#         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
#         ('TOPPADDING', (0, 0), (-1, -1), 8),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
#     ]))
#     story.append(risk_table)
#     story.append(Spacer(1, 0.2*inch))

#     # Mitigation Strategy Section
#     story.append(Paragraph("<b>Mitigation Strategy</b>", styles['CustomHeading2']))
#     story.append(Spacer(1, 0.1*inch))
#     story.append(Paragraph("<b>Recommended Mitigation Actions:</b>", styles['CustomBodyBold']))
#     recs = ai_text.get("recommendations", "")
#     for line in _split_bullets(recs):
#         if line:
#             story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    
#     story.append(Spacer(1, 0.1*inch))
#     story.append(Paragraph("<b>Compensatory Controls / Work Around:</b>", styles['CustomBodyBold']))
#     compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
#     story.append(Paragraph(compensatory_text, styles['CustomBody']))
#     story.append(Spacer(1, 0.25*inch))

#     # CISO & CIO Recommendation Section
#     story.append(Paragraph("<b>CISO &amp; CIO Recommendation</b>", styles['CustomHeading2']))
#     story.append(Spacer(1, 0.1*inch))
#     story.append(Paragraph("Please select the recommended action:", styles['CustomBody']))
#     story.append(Paragraph("☐ Create New Control(s)     ☐ Avoid Risk     ☐ Fix Current Control(s)     ☐ Accept Risk     ☐ Transfer Risk", styles['CustomBody']))
#     story.append(Paragraph("If transferring risk, enter the party name: _________________________________________________", styles['CustomBody']))
#     story.append(Spacer(1, 0.15*inch))
    
#     # CISO/CIO Signature Table
#     ciso_data = [
#         [Paragraph("<b>Role</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Name</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Signature</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Date</b>", styles['CustomBodyBold'])],
#         [Paragraph("CISO", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody'])],
#         [Paragraph("CIO", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody'])]
#     ]
#     ciso_table = Table(ciso_data, colWidths=[1.2*inch, 2.5*inch, 2.3*inch, 1.5*inch], rowHeights=[0.35*inch, 0.5*inch, 0.5*inch])
#     ciso_table.setStyle(TableStyle([
#         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
#         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
#         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
#         ('FONTSIZE', (0, 0), (-1, -1), 11),
#         ('GRID', (0, 0), (-1, -1), 1, colors.black),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('LEFTPADDING', (0, 0), (-1, -1), 8),
#         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
#         ('TOPPADDING', (0, 0), (-1, -1), 8),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
#         ('LINEBELOW', (0, 0), (-1, 0), 1.5, colors.black),  # Bold line under header
#     ]))
#     story.append(ciso_table)
#     story.append(Spacer(1, 0.2*inch))

#     # Management Review & Approval Section
#     story.append(Paragraph("<b>Management Review &amp; Approval</b>", styles['CustomHeading2']))
#     story.append(Spacer(1, 0.1*inch))
#     story.append(Paragraph("<b>Please provide your feedback on the following questions:</b>", styles['CustomBodyBold']))
#     story.append(Spacer(1, 0.1*inch))
    
#     # Questions table
#     question_style = ParagraphStyle(
#         'QuestionStyle',
#         parent=styles['CustomBody'],
#         fontSize=10,
#         leading=12
#     )
    
#     questions_data = [
#         [Paragraph("<b>Question</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Response</b>", styles['CustomBodyBold'])],
#         [Paragraph("Do you agree with the identified risk?<br/>If NO, please explain:", question_style), 
#          Paragraph("", styles['CustomBody'])],
#         [Paragraph("Do you agree with the recommendations?<br/>If NO, please explain:", question_style), 
#          Paragraph("", styles['CustomBody'])],
#         [Paragraph("Alternative mitigation options (if any):", question_style), 
#          Paragraph("", styles['CustomBody'])]
#     ]
#     questions_table = Table(questions_data, colWidths=[3.2*inch, 5*inch], rowHeights=[0.35*inch, 0.6*inch, 0.6*inch, 0.5*inch])
#     questions_table.setStyle(TableStyle([
#         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
#         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
#         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
#         ('FONTSIZE', (0, 0), (-1, -1), 11),
#         ('GRID', (0, 0), (-1, -1), 1, colors.black),
#         ('VALIGN', (0, 0), (-1, -1), 'TOP'),
#         ('LEFTPADDING', (0, 0), (-1, -1), 8),
#         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
#         ('TOPPADDING', (0, 0), (-1, -1), 8),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
#         ('LINEBELOW', (0, 0), (-1, 0), 1.5, colors.black),  # Bold line under header
#     ]))
#     story.append(questions_table)
#     story.append(Spacer(1, 0.2*inch))

#     # Final Acknowledgement
#     story.append(Paragraph("<b>ACKNOWLEDGEMENT:</b> Signing below constitutes acknowledgement and acceptance of the risk outlined above. Please stamp this document to seal acceptance.", styles['CustomBodyBold']))
#     story.append(Spacer(1, 0.15*inch))
    
#     # Final Signature Table
#     sig_data = [
#         [Paragraph("<b>Role</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Name</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Signature</b>", styles['CustomBodyBold']), 
#          Paragraph("<b>Date</b>", styles['CustomBodyBold'])],
#         [Paragraph("Data Owner", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody'])],
#         [Paragraph("Risk Owner", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody'])],
#         [Paragraph("Management", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody']), 
#          Paragraph("", styles['CustomBody'])]
#     ]
#     sig_table = Table(sig_data, colWidths=[1.2*inch, 2.5*inch, 2.3*inch, 1.5*inch], rowHeights=[0.35*inch, 0.5*inch, 0.5*inch, 0.5*inch])
#     sig_table.setStyle(TableStyle([
#         ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
#         ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
#         ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
#         ('FONTSIZE', (0, 0), (-1, -1), 11),
#         ('GRID', (0, 0), (-1, -1), 1, colors.black),
#         ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
#         ('LEFTPADDING', (0, 0), (-1, -1), 8),
#         ('RIGHTPADDING', (0, 0), (-1, -1), 8),
#         ('TOPPADDING', (0, 0), (-1, -1), 8),
#         ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
#         ('LINEBELOW', (0, 0), (-1, 0), 1.5, colors.black),  # Bold line under header
#     ]))
#     story.append(sig_table)

#     doc.build(story)

# ------------------
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, landscape, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import datetime
from pathlib import Path
import re

# Register Times New Roman (using reportlab's built-in Times-Roman)
# Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic are available by default

# Logo path
LOGO_PATH = Path(__file__).parent / "assets" / "logo.png"

def add_logo_to_story(story):
    """Add logo to PDF story if it exists"""
    if LOGO_PATH.exists():
        try:
            # Create image with max width of 2 inches, maintaining aspect ratio
            logo = Image(str(LOGO_PATH), width=2*inch, height=2*inch, kind='proportional')
            logo.hAlign = 'CENTER'
            story.append(logo)
            story.append(Spacer(1, 0.2*inch))
        except Exception as e:
            # If logo fails to load, just continue without it
            pass

# --- Helper Functions ---
def _ensure_string(value) -> str:
    """Convert any AI response value to a clean string."""
    if isinstance(value, str):
        return value
    elif isinstance(value, (list, tuple)):
        return "• " + "\n• ".join(str(item).strip() for item in value if str(item).strip())
    elif isinstance(value, dict):
        return str(value)
    else:
        return str(value)

def _split_bullets(text: str):
    """Split a string by '•' and clean items."""
    if not text:
        return []
    parts = text.split("•")
    items = []
    for part in parts:
        cleaned = part.strip()
        if cleaned:
            items.append(cleaned)
    return items

def parse_currency_range(range_str: str) -> tuple[float, float]:
    """Parse currency range"""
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

def parse_percentage_range(range_str: str) -> tuple[float, float]:
    """Parse percentage range"""
    try:
        parts = re.findall(r'\d+\.?\d*', range_str)
        if len(parts) >= 2:
            return (float(parts[0]), float(parts[1]))
        elif len(parts) == 1:
            return (float(parts[0]), float('inf'))
        return (0.0, 0.0)
    except:
        return (0.0, 0.0)

def _get_quantitative_risk_level(ale: float, criteria) -> str:
    """Dynamically determine risk level"""
    sorted_criteria = []
    for range_str, level in criteria.criteria.items():
        lower, upper = parse_currency_range(range_str)
        sorted_criteria.append((lower, upper, level))
    
    sorted_criteria.sort(key=lambda x: x[0], reverse=True)
    
    for lower, upper, level in sorted_criteria:
        if ale >= lower:
            return level
    
    return list(criteria.criteria.values())[0] if criteria.criteria else "Unknown"

def _get_qualitative_status(risk_pct: float, criteria) -> str:
    """Dynamically determine qualitative risk status"""
    sorted_criteria = []
    for range_str, status in criteria.criteria.items():
        lower, upper = parse_percentage_range(range_str)
        sorted_criteria.append((lower, upper, status))
    
    sorted_criteria.sort(key=lambda x: x[0])
    
    for lower, upper, status in sorted_criteria:
        if lower <= risk_pct < upper:
            return status
    
    return list(criteria.criteria.values())[-1] if criteria.criteria else "Unknown"

def _get_qualitative_risk_percentage(impact: int, likelihood: int, controllability: int) -> float:
    """Calculate qualitative risk percentage"""
    raw = impact * likelihood * (6 - controllability)
    return min(100.0, (raw / 125.0) * 100)

# --- Custom Styles with Times New Roman ---
def get_custom_styles():
    """Get custom styles with Times-Roman font"""
    styles = getSampleStyleSheet()
    
    # Title style
    styles.add(ParagraphStyle(
        name='CustomTitle',
        parent=styles['Heading1'],
        fontName='Times-Bold',
        fontSize=16,
        textColor=colors.black,
        spaceAfter=12,
        alignment=TA_CENTER
    ))
    
    # Heading 1
    styles.add(ParagraphStyle(
        name='CustomHeading1',
        parent=styles['Heading1'],
        fontName='Times-Bold',
        fontSize=14,
        textColor=colors.black,
        spaceAfter=6,
        spaceBefore=12,
        alignment=TA_LEFT
    ))
    
    # Heading 2
    styles.add(ParagraphStyle(
        name='CustomHeading2',
        parent=styles['Heading2'],
        fontName='Times-Bold',
        fontSize=12,
        textColor=colors.black,
        spaceAfter=4,
        spaceBefore=10,
        alignment=TA_LEFT
    ))
    
    # Normal body text
    styles.add(ParagraphStyle(
        name='CustomBody',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        textColor=colors.black,
        alignment=TA_JUSTIFY,
        spaceAfter=6
    ))
    
    # Bold body text
    styles.add(ParagraphStyle(
        name='CustomBodyBold',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=11,
        textColor=colors.black,
        alignment=TA_LEFT,
        spaceAfter=6
    ))
    
    # Bullet point style
    styles.add(ParagraphStyle(
        name='CustomBullet',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=11,
        textColor=colors.black,
        leftIndent=20,
        bulletIndent=10,
        spaceAfter=4
    ))
    
    return styles

def create_table_with_style(data, col_widths=None):
    """Create a professional table with Times-Roman font"""
    table = Table(data, colWidths=col_widths)
    table.setStyle(TableStyle([
        # Header row
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Times-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 11),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        
        # Body rows
        ('FONTNAME', (0, 1), (-1, -1), 'Times-Roman'),
        ('FONTSIZE', (0, 1), (-1, -1), 11),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 1), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 1), (-1, -1), 8),
    ]))
    return table


# --- REPORT 1: Technical Risk Assessment ---
def create_report_one_pdf(report_data, output_path: str, ai_text: dict):
    doc = SimpleDocTemplate(output_path, pagesize=letter,
                           topMargin=0.75*inch, bottomMargin=0.75*inch,
                           leftMargin=1*inch, rightMargin=1*inch)
    story = []
    styles = get_custom_styles()

    # Add logo if exists
    add_logo_to_story(story)

    # Title
    story.append(Paragraph("Technical Risk Assessment Report", styles['CustomTitle']))
    story.append(Spacer(1, 0.15*inch))

    # 1. Company Overview
    story.append(Paragraph("1. Company Overview", styles['CustomHeading1']))
    story.append(Paragraph(f"• Company Name: {report_data.Company_Info.Company_ID}", styles['CustomBullet']))
    story.append(Paragraph(f"• Asset Value: {report_data.Company_Info.Asset_Value}", styles['CustomBullet']))
    story.append(Paragraph(f"• Asset Type: {report_data.Company_Info.Assetname or 'Not specified'}", styles['CustomBullet']))
    
    story.append(Paragraph("This report evaluates the company's risk exposure based on both quantitative and qualitative analysis, including the likelihood and financial impact of potential threats.", styles['CustomBody']))
    story.append(Spacer(1, 0.1*inch))

    # 2. Quantitative Risk Assessment
    story.append(Paragraph("2. Quantitative Risk Assessment", styles['CustomHeading1']))

    # 2.1 Risk Calculations
    story.append(Paragraph("2.1 Risk Calculations", styles['CustomHeading2']))
    story.append(Paragraph("The following table outlines the calculated Single Loss Expectancy (SLE) and Annualized Loss Expectancy (ALE) for each threat agent. These values were calculated using the following formulas:", styles['CustomBody']))
    
    story.append(Paragraph("• Single Loss Expectancy (SLE): SLE = Asset Value × (EF / 100)", styles['CustomBullet']))
    story.append(Paragraph("• Annualized Loss Expectancy (ALE): ALE = SLE × ARO", styles['CustomBullet']))
    story.append(Spacer(1, 0.1*inch))

    q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
    total_ale_before = 0
    for q in report_data.Quantitative:
        ale = q.Annualized_Loss_Expectancy
        risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
        total_ale_before += ale
        q_data.append([
            q.Threat_Agent,
            f"{q.Exposure_Factor}%",
            f"€{q.Single_Loss_Expectancy:,.0f}",
            str(q.Annual_Rate_of_Occurrence),
            f"€{ale:,.0f}",
            risk_level
        ])
    
    story.append(create_table_with_style(q_data))
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale_before:,.0f}</b>", styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))

    # 2.2 Likelihood
    story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
    story.append(Paragraph("The likelihood of a risk occurring is derived from the Annual Rate of Occurrence (ARO), expressed as a percentage chance per year.", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
    for q in report_data.Quantitative:
        likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
        likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
    story.append(create_table_with_style(likelihood_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
    likelihood_text = ai_text.get("likelihood_interpretation", "")
    for line in _split_bullets(likelihood_text):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 2.3 SLE Impact
    story.append(Paragraph("2.3 Immediate Cost Impact (SLE)", styles['CustomHeading2']))
    story.append(Paragraph("The Single Loss Expectancy (SLE) represents the immediate financial loss the company would face if these risks materialized today.", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    sle_data = [["Threat Agent", "SLE (€)"]]
    for q in report_data.Quantitative:
        sle_data.append([q.Threat_Agent, f"€{q.Single_Loss_Expectancy:,.0f}"])
    
    story.append(create_table_with_style(sle_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
    sle_text = ai_text.get("sle_interpretation", "")
    for line in _split_bullets(sle_text):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 2.4 Mitigation Impact
    story.append(Paragraph("2.4 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
    story.append(Paragraph("Implementing safeguards can significantly reduce the Annualized Loss Expectancy (ALE). Below are the key figures after applying these safeguards:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    mitigation_data = [["Parameter", "Value (€)"]]
    mitigation_data.append(["Insurance Contribution", f"€{cb.Insurance_Contribution:,.0f}"])
    mitigation_data.append(["Deductible", f"€{cb.Deductible:,.0f}"])
    mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
    mitigation_data.append(["Annual Cost of Safeguard (ACS)", f"{cb.Annual_Cost_of_Safeguard}"])
    mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
    mitigation_data.append(["Value of Safeguard", f"€{cb.Value_of_Safeguard:,.2f}"])
    
    story.append(create_table_with_style(mitigation_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
    mitigation_text = ai_text.get("mitigation_interpretation", "")
    for line in _split_bullets(mitigation_text):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 3. Qualitative Assessment
    story.append(Paragraph("3. Qualitative Risk Assessment", styles['CustomHeading1']))
    story.append(Paragraph("The qualitative risk assessment evaluates each threat based on its Impact, Likelihood, and Controllability, resulting in a Risk Score calculated as: Risk Score = Impact × Likelihood × Controllability", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    qual_data = [["Threat", "Vulnerability", "Impact", "Likelihood", "Controllability", "Risk Score", "Status"]]
    for qual in report_data.Qualitative:
        calc_pct = _get_qualitative_risk_percentage(qual.Impact, qual.Likelihood, qual.Controllability)
        status = _get_qualitative_status(calc_pct, report_data.Company_Qualitative_Risk_Criteria_Acceptance)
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
    
    story.append(create_table_with_style(qual_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
    qual_text = ai_text.get("qualitative_interpretation", "")
    for line in _split_bullets(qual_text):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 4. Risk Acceptance Criteria
    story.append(Paragraph("4. Risk Acceptance", styles['CustomHeading1']))
    story.append(Spacer(1, 0.1*inch))
    
    story.append(Paragraph("4.1 Qualitative Risk Acceptance", styles['CustomHeading2']))
    story.append(Paragraph("The company's qualitative risk acceptance criteria are defined as follows:", styles['CustomBody']))
    story.append(Spacer(1, 0.1*inch))
    
    qual_criteria_data = [["Risk Percentage", "Acceptance Level"]]
    for range_str, status in report_data.Company_Qualitative_Risk_Criteria_Acceptance.criteria.items():
        qual_criteria_data.append([range_str, status])
    story.append(create_table_with_style(qual_criteria_data))
    story.append(Spacer(1, 0.3*inch))
    
    story.append(Paragraph("4.2 Quantitative Business Impact", styles['CustomHeading2']))
    story.append(Paragraph("The company's quantitative risk criteria based on business impact are:", styles['CustomBody']))
    story.append(Spacer(1, 0.1*inch))
    
    quant_criteria_data = [["Business Impact (€)", "Risk Level"]]
    for range_str, level in report_data.Company_Quantitative_Risk_Criteria.criteria.items():
        quant_criteria_data.append([range_str, level])
    story.append(create_table_with_style(quant_criteria_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
    risk_level = _get_quantitative_risk_level(total_ale_before, report_data.Company_Quantitative_Risk_Criteria)
    story.append(Paragraph(f"• Given the ALE of €{total_ale_before:,.0f}, the company's financial exposure falls into the '{risk_level}' risk category.", styles['CustomBullet']))
    
    # Use AI-generated risk acceptance statement
    risk_acceptance_text = ai_text.get("risk_acceptance_statement", "Mitigation is recommended to reduce the risk to acceptable levels as defined by company criteria.")
    story.append(Paragraph(risk_acceptance_text, styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))

    # 5. Expected Losses Over 5 Years
    story.append(Paragraph("5. Expected Losses Over 5-Year Horizon", styles['CustomHeading1']))
    story.append(Paragraph("The Expected Loss over a 5-year period is calculated by multiplying the ALE by 5 years, considering both scenarios with and without safeguards:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Analysis:</b>", styles['CustomBodyBold']))
    five_year_text = ai_text.get("five_year_projection", "")
    for line in _split_bullets(five_year_text):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 6. Summary and Recommendations
    story.append(Paragraph("6. Summary and Recommendations", styles['CustomHeading1']))
    story.append(Spacer(1, 0.1*inch))
    
    sorted_threats = sorted(report_data.Quantitative, key=lambda x: x.Annualized_Loss_Expectancy, reverse=True)
    story.append(Paragraph("<b>Highest Priority Risks:</b>", styles['CustomBodyBold']))
    for threat in sorted_threats[:3]:
        risk_level = _get_quantitative_risk_level(threat.Annualized_Loss_Expectancy, report_data.Company_Quantitative_Risk_Criteria)
        story.append(Paragraph(f"• {threat.Threat_Agent}: SLE €{threat.Single_Loss_Expectancy:,.0f}, ALE €{threat.Annualized_Loss_Expectancy:,.0f}, Risk Level: {risk_level}", styles['CustomBullet']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Key Recommendations:</b>", styles['CustomBodyBold']))
    story.append(Paragraph(f"• Implement safeguards to reduce ALE from €{total_ale_before:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, representing a net risk reduction of €{total_ale_before - cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f} annually.", styles['CustomBullet']))
    
    # Add AI-generated specific recommendations
    key_recs_text = ai_text.get("key_recommendations", "")
    for line in _split_bullets(key_recs_text):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))

    doc.build(story)


# --- REPORT 2: Professional Analysis Report ---
def create_report_two_pdf(report_data, output_path: str, ai_text: dict):
    doc = SimpleDocTemplate(output_path, pagesize=letter,
                           topMargin=0.75*inch, bottomMargin=0.75*inch,
                           leftMargin=1*inch, rightMargin=1*inch)
    story = []
    styles = get_custom_styles()

    # Add logo if exists
    add_logo_to_story(story)

    # Title
    story.append(Paragraph("Professional Analysis Report", styles['CustomTitle']))
    story.append(Spacer(1, 0.3*inch))

    # 1. Executive Summary
    story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
    story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))

    # 2. Risk Findings and Insights
    story.append(Paragraph("2. Risk Findings and Insights", styles['CustomHeading1']))
    story.append(Spacer(1, 0.1*inch))

    # 2.1 Quantitative Risk Assessment
    story.append(Paragraph("2.1 Quantitative Risk Assessment", styles['CustomHeading2']))
    story.append(Paragraph("The following table presents the quantitative risk analysis for identified threats, including exposure factors, financial impacts, and risk classifications based on company criteria:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    q_data = [["Threat Agent", "EF (%)", "SLE (€)", "ARO", "ALE (€)", "Risk Level"]]
    total_ale = 0
    for q in report_data.Quantitative:
        ale = q.Annualized_Loss_Expectancy
        risk_level = _get_quantitative_risk_level(ale, report_data.Company_Quantitative_Risk_Criteria)
        total_ale += ale
        q_data.append([
            q.Threat_Agent,
            f"{q.Exposure_Factor}%",
            f"€{q.Single_Loss_Expectancy:,.0f}",
            str(q.Annual_Rate_of_Occurrence),
            f"€{ale:,.0f}",
            risk_level
        ])
    
    story.append(create_table_with_style(q_data))
    story.append(Spacer(1, 0.15*inch))
    story.append(Paragraph(f"<b>Total ALE Before Safeguard: €{total_ale:,.0f}</b>", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Quantitative Analysis:</b>", styles['CustomBodyBold']))
    quant_insights = ai_text.get("quantitative_insights", "")
    for line in _split_bullets(quant_insights):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 2.2 Likelihood Analysis
    story.append(Paragraph("2.2 Likelihood of Occurrence", styles['CustomHeading2']))
    story.append(Paragraph("The likelihood assessment translates the Annual Rate of Occurrence (ARO) into annual probability percentages:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    likelihood_data = [["Threat Agent", "ARO (per year)", "Likelihood (%)"]]
    for q in report_data.Quantitative:
        likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
        likelihood_data.append([q.Threat_Agent, str(q.Annual_Rate_of_Occurrence), f"{likelihood_pct}%"])
    
    story.append(create_table_with_style(likelihood_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Interpretation:</b>", styles['CustomBodyBold']))
    for q in report_data.Quantitative:
        likelihood_pct = min(100, q.Annual_Rate_of_Occurrence * 10)
        story.append(Paragraph(f"• The likelihood of {q.Threat_Agent} occurring annually is {likelihood_pct}% based on {q.Annual_Rate_of_Occurrence} expected occurrence(s) per year.", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 2.3 Risk Mitigation and Financial Impact
    story.append(Paragraph("2.3 Risk Mitigation and Financial Impact", styles['CustomHeading2']))
    story.append(Paragraph("The cost-benefit analysis demonstrates the financial value of implementing comprehensive safeguards:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    mitigation_data = [["Metric", "Value (€)"]]
    mitigation_data.append(["ALE Before Safeguard", f"€{total_ale:,.0f}"])
    mitigation_data.append(["ALE After Safeguard", f"€{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}"])
    mitigation_data.append(["Value of Safeguard (Annual Savings)", f"€{cb.Value_of_Safeguard:,.2f}"])
    mitigation_data.append(["Mitigation Budget", f"€{cb.Mitigation_Budget:,.0f}"])
    roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
    mitigation_data.append(["ROI", f"{roi:.2f}x"])
    
    story.append(create_table_with_style(mitigation_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Financial Justification:</b>", styles['CustomBodyBold']))
    mitigation_just = ai_text.get("mitigation_justification", "")
    for line in _split_bullets(mitigation_just):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 3. Recommendations
    story.append(Paragraph("3. Recommendations", styles['CustomHeading1']))
    story.append(Paragraph("Based on the risk assessment findings, the following strategic recommendations are provided to strengthen the organization's security posture:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    recs = ai_text.get("recommendations", "")
    for line in _split_bullets(recs):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 4. Conclusion
    story.append(Paragraph("4. Conclusion", styles['CustomHeading1']))
    story.append(Paragraph(f"The risk assessment reveals a total exposure of €{total_ale:,.0f} annually without mitigation. Implementing the recommended safeguards with a budget of €{cb.Mitigation_Budget:,.0f} will reduce this exposure to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding annual savings of €{cb.Value_of_Safeguard:,.2f}. This represents a strong return on investment and significantly improves the organization's risk posture.", styles['CustomBody']))

    doc.build(story)


# --- REPORT 3: Executive Report ---
def create_report_three_pdf(report_data, output_path: str, ai_text: dict):
    doc = SimpleDocTemplate(output_path, pagesize=letter,
                           topMargin=0.75*inch, bottomMargin=0.75*inch,
                           leftMargin=1*inch, rightMargin=1*inch)
    story = []
    styles = get_custom_styles()

    # Add logo if exists
    add_logo_to_story(story)

    # Title
    story.append(Paragraph("Executive Report", styles['CustomTitle']))
    story.append(Spacer(1, 0.3*inch))

    # 1. Executive Summary
    story.append(Paragraph("1. Executive Summary", styles['CustomHeading1']))
    story.append(Paragraph(_ensure_string(ai_text.get("executive_summary", "")), styles['CustomBody']))
    story.append(Spacer(1, 0.3*inch))

    # 2. Key Findings
    story.append(Paragraph("2. Key Findings", styles['CustomHeading1']))
    story.append(Paragraph("The following table summarizes the most critical risks facing the organization:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    findings_data = [["Threat Agent", "SLE (€)", "ALE (€)", "Risk Level"]]
    for q in report_data.Quantitative:
        risk_level = _get_quantitative_risk_level(
            q.Annualized_Loss_Expectancy,
            report_data.Company_Quantitative_Risk_Criteria
        )
        findings_data.append([
            q.Threat_Agent,
            f"€{q.Single_Loss_Expectancy:,.0f}",
            f"€{q.Annualized_Loss_Expectancy:,.0f}",
            risk_level
        ])
    
    story.append(create_table_with_style(findings_data))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Key Risk Insights:</b>", styles['CustomBodyBold']))
    key_findings = ai_text.get("key_findings", "")
    for line in _split_bullets(key_findings):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 3. Financial Impact
    story.append(Paragraph("3. Financial Impact", styles['CustomHeading1']))
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    cb = report_data.Information_Security_Cost_Benefit_Analysis[0]
    
    story.append(Paragraph(_ensure_string(ai_text.get("financial_impact", "")), styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    story.append(Paragraph("<b>Financial Summary:</b>", styles['CustomBodyBold']))
    story.append(Paragraph(f"• Current Annual Risk Exposure: €{total_ale:,.0f}", styles['CustomBullet']))
    story.append(Paragraph(f"• Proposed Mitigation Investment: €{cb.Mitigation_Budget:,.0f}", styles['CustomBullet']))
    story.append(Paragraph(f"• Reduced Annual Exposure: €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}", styles['CustomBullet']))
    story.append(Paragraph(f"• Annual Savings: €{cb.Value_of_Safeguard:,.2f}", styles['CustomBullet']))
    roi = cb.Value_of_Safeguard / cb.Mitigation_Budget if cb.Mitigation_Budget > 0 else 0
    story.append(Paragraph(f"• Return on Investment: {roi:.2f}x", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 4. Key Recommendations
    story.append(Paragraph("4. Key Recommendations", styles['CustomHeading1']))
    story.append(Paragraph("The following strategic actions are recommended for Board approval:", styles['CustomBody']))
    story.append(Spacer(1, 0.2*inch))
    
    recs = ai_text.get("key_recommendations", "")
    for line in _split_bullets(recs):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    story.append(Spacer(1, 0.3*inch))

    # 5. Conclusion
    story.append(Paragraph("5. Conclusion", styles['CustomHeading1']))
    story.append(Paragraph(f"Approving the recommended €{cb.Mitigation_Budget:,.0f} investment will reduce annual exposure from €{total_ale:,.0f} to €{cb.Annualized_Loss_Expectancy_After_Safeguard:,.2f}, yielding €{cb.Value_of_Safeguard:,.2f} in annual savings and aligning risk with the company's stated appetite. This investment is essential to protect organizational assets and maintain operational resilience.", styles['CustomBody']))

    doc.build(story)


# --- REPORT 4: Risk Acceptance Form ---
def create_report_four_pdf(report_data, output_path: str, ai_text: dict):
    doc = SimpleDocTemplate(output_path, pagesize=landscape(A4),
                           topMargin=0.75*inch, bottomMargin=0.75*inch,
                           leftMargin=1*inch, rightMargin=1*inch)
    story = []
    styles = get_custom_styles()

    # Add logo if exists
    add_logo_to_story(story)

    # Title with underline
    title_text = '<u><b>Risk Acceptance Form</b></u>'
    story.append(Paragraph(title_text, styles['CustomTitle']))
    story.append(Spacer(1, 0.3*inch))

    # Header Information Table
    header_data = [
        [Paragraph("<b>Company Name:</b>", styles['CustomBodyBold']), 
         Paragraph(report_data.Company_Info.Company_ID.strip('{}'), styles['CustomBody'])],
        [Paragraph("<b>Date Generated:</b>", styles['CustomBodyBold']), 
         Paragraph(datetime.now().strftime('%d/%m/%Y'), styles['CustomBody'])],
        [Paragraph("<b>Asset/Service/Location Name:</b>", styles['CustomBodyBold']), 
         Paragraph(report_data.Company_Info.Assetname or "N/A", styles['CustomBody'])],
        [Paragraph("<b>Generated By:</b>", styles['CustomBodyBold']), 
         Paragraph("CETBIX SECURITY SYSTEM", styles['CustomBody'])]
    ]
    header_table = Table(header_data, colWidths=[2*inch, 6*inch])
    header_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(header_table)
    story.append(Spacer(1, 0.2*inch))

    # Risk Details Section
    story.append(Paragraph("<b>Risk Details</b>", styles['CustomHeading2']))
    story.append(Spacer(1, 0.1*inch))
    
    threats = ", ".join([q.Threat_Agent for q in report_data.Quantitative])
    total_ale = sum(q.Annualized_Loss_Expectancy for q in report_data.Quantitative)
    
    # Use Paragraph objects for proper text wrapping
    risk_data = [
        [Paragraph("<b>Identified Risk(s):</b>", styles['CustomBodyBold']), 
         Paragraph(threats, styles['CustomBody'])],
        [Paragraph("<b>Observation:</b>", styles['CustomBodyBold']), 
         Paragraph(f"Deferred mitigation of {threats} may result in financial loss, reputational damage, or regulatory penalties.", styles['CustomBody'])],
        [Paragraph("<b>Annual Financial Impact:</b>", styles['CustomBodyBold']), 
         Paragraph(f"€{total_ale:,.2f}", styles['CustomBody'])],
        [Paragraph("<b>Duration of Acceptance:</b>", styles['CustomBodyBold']), 
         Paragraph("12 months from date of signature, unless renewed.", styles['CustomBody'])]
    ]
    risk_table = Table(risk_data, colWidths=[2.2*inch, 6*inch])
    risk_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(risk_table)
    story.append(Spacer(1, 0.2*inch))

    # Mitigation Strategy Section
    story.append(Paragraph("<b>Mitigation Strategy</b>", styles['CustomHeading2']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("<b>Recommended Mitigation Actions:</b>", styles['CustomBodyBold']))
    recs = ai_text.get("recommendations", "")
    for line in _split_bullets(recs):
        if line:
            story.append(Paragraph(f"• {line}", styles['CustomBullet']))
    
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("<b>Compensatory Controls / Work Around:</b>", styles['CustomBodyBold']))
    compensatory_text = ai_text.get("compensatory_controls", "Continuous monitoring, quarterly audits, and incident response readiness.")
    story.append(Paragraph(compensatory_text, styles['CustomBody']))
    story.append(Spacer(1, 0.25*inch))

    # CISO & CIO Recommendation Section
    story.append(Paragraph("<b>CISO &amp; CIO Recommendation</b>", styles['CustomHeading2']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("Please select the recommended action:", styles['CustomBody']))
    story.append(Paragraph("☐ Create New Control(s)     ☐ Avoid Risk     ☐ Fix Current Control(s)     ☐ Accept Risk     ☐ Transfer Risk", styles['CustomBody']))
    story.append(Paragraph("If transferring risk, enter the party name: _________________________________________________", styles['CustomBody']))
    story.append(Spacer(1, 0.15*inch))
    
    # CISO/CIO Signature Table
    ciso_data = [
        [Paragraph("<b>Role</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Name</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Signature</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Date</b>", styles['CustomBodyBold'])],
        [Paragraph("CISO", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody'])],
        [Paragraph("CIO", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody'])]
    ]
    ciso_table = Table(ciso_data, colWidths=[1.2*inch, 2.5*inch, 2.3*inch, 1.5*inch], rowHeights=[0.35*inch, 0.5*inch, 0.5*inch])
    ciso_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LINEBELOW', (0, 0), (-1, 0), 1.5, colors.black),  # Bold line under header
    ]))
    story.append(ciso_table)
    story.append(Spacer(1, 0.2*inch))

    # Management Review & Approval Section
    story.append(Paragraph("<b>Management Review &amp; Approval</b>", styles['CustomHeading2']))
    story.append(Spacer(1, 0.1*inch))
    story.append(Paragraph("<b>Please provide your feedback on the following questions:</b>", styles['CustomBodyBold']))
    story.append(Spacer(1, 0.1*inch))
    
    # Questions table
    question_style = ParagraphStyle(
        'QuestionStyle',
        parent=styles['CustomBody'],
        fontSize=10,
        leading=12
    )
    
    questions_data = [
        [Paragraph("<b>Question</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Response</b>", styles['CustomBodyBold'])],
        [Paragraph("Do you agree with the identified risk?<br/>If NO, please explain:", question_style), 
         Paragraph("", styles['CustomBody'])],
        [Paragraph("Do you agree with the recommendations?<br/>If NO, please explain:", question_style), 
         Paragraph("", styles['CustomBody'])],
        [Paragraph("Alternative mitigation options (if any):", question_style), 
         Paragraph("", styles['CustomBody'])]
    ]
    questions_table = Table(questions_data, colWidths=[3.2*inch, 5*inch], rowHeights=[0.35*inch, 0.6*inch, 0.6*inch, 0.5*inch])
    questions_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LINEBELOW', (0, 0), (-1, 0), 1.5, colors.black),  # Bold line under header
    ]))
    story.append(questions_table)
    story.append(Spacer(1, 0.2*inch))

    # Final Acknowledgement
    story.append(Paragraph("<b>ACKNOWLEDGEMENT:</b> Signing below constitutes acknowledgement and acceptance of the risk outlined above. Please stamp this document to seal acceptance.", styles['CustomBodyBold']))
    story.append(Spacer(1, 0.15*inch))
    
    # Final Signature Table
    sig_data = [
        [Paragraph("<b>Role</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Name</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Signature</b>", styles['CustomBodyBold']), 
         Paragraph("<b>Date</b>", styles['CustomBodyBold'])],
        [Paragraph("Data Owner", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody'])],
        [Paragraph("Risk Owner", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody'])],
        [Paragraph("Management", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody']), 
         Paragraph("", styles['CustomBody'])]
    ]
    sig_table = Table(sig_data, colWidths=[1.2*inch, 2.5*inch, 2.3*inch, 1.5*inch], rowHeights=[0.35*inch, 0.5*inch, 0.5*inch, 0.5*inch])
    sig_table.setStyle(TableStyle([
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, 0), 'CENTER'),
        ('ALIGN', (0, 1), (-1, -1), 'LEFT'),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
        ('TOPPADDING', (0, 0), (-1, -1), 8),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 8),
        ('LINEBELOW', (0, 0), (-1, 0), 1.5, colors.black),  # Bold line under header
    ]))
    story.append(sig_table)

    doc.build(story)

