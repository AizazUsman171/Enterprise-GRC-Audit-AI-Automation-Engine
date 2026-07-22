import json
from pydantic import BaseModel, Field, model_validator
from pydantic.config import ConfigDict

# Test data
test_json = """
{
  "Company Info": {
    "Company ID": "{0004}",
    "Asset Value": "€ 800.000,00",
    "Assetname": "{X}"
  },
  "Company Qualitative Risk Criteria Acceptance": {
    "0% - 2%": "Accepted",
    "2% - 3%": "Tolerated",
    "3% - 6%": "Reject"
  },
  "Company Quantitative Risk Criteria (Business Impact)": {
    "€1 Million": "Very Low",
    "€1 - €5 Million": "Low",
    "€5 - €10 Million": "Medium",
    "€10 - €100 Million": "High",
    "€100+ Million": "Very High"
  }
}
"""

# Models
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
        print(f"\n=== QualitativeRiskCriteria Validator ===")
        print(f"Input type: {type(values)}")
        print(f"Input value: {values}")
        
        if isinstance(values, dict):
            criteria_dict = {}
            for k, v in values.items():
                print(f"  Key: '{k}' (type={type(k)}), Value: '{v}' (type={type(v)})")
                if k != 'criteria' and isinstance(v, str):
                    criteria_dict[k] = v
            
            values['criteria'] = criteria_dict
            print(f"Built criteria: {criteria_dict}")
        return values

class CompanyQuantitativeRiskCriteria(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra='allow')
    criteria: dict[str, str] = Field(default_factory=dict)
    
    @model_validator(mode='before')
    @classmethod
    def build_criteria(cls, values):
        print(f"\n=== QuantitativeRiskCriteria Validator ===")
        print(f"Input type: {type(values)}")
        print(f"Input value: {values}")
        
        if isinstance(values, dict):
            criteria_dict = {}
            for k, v in values.items():
                print(f"  Key: '{k}' (type={type(k)}), Value: '{v}' (type={type(v)})")
                if k != 'criteria' and isinstance(v, str):
                    criteria_dict[k] = v
            
            values['criteria'] = criteria_dict
            print(f"Built criteria: {criteria_dict}")
        return values

# Test parsing
try:
    data = json.loads(test_json)
    
    print("\n" + "="*80)
    print("Testing CompanyInfo...")
    company_info = CompanyInfo(**data["Company Info"])
    print(f"✓ CompanyInfo parsed successfully")
    print(f"  Company ID: {company_info.Company_ID}")
    
    print("\n" + "="*80)
    print("Testing Qualitative Criteria...")
    qual_criteria = CompanyQualitativeRiskCriteriaAcceptance(**data["Company Qualitative Risk Criteria Acceptance"])
    print(f"✓ Qualitative criteria parsed successfully")
    print(f"  Criteria: {qual_criteria.criteria}")
    
    print("\n" + "="*80)
    print("Testing Quantitative Criteria...")
    quant_criteria = CompanyQuantitativeRiskCriteria(**data["Company Quantitative Risk Criteria (Business Impact)"])
    print(f"✓ Quantitative criteria parsed successfully")
    print(f"  Criteria: {quant_criteria.criteria}")
    
    print("\n" + "="*80)
    print("ALL TESTS PASSED!")
    
except Exception as e:
    import traceback
    print("\n" + "="*80)
    print("ERROR:")
    print(traceback.format_exc())