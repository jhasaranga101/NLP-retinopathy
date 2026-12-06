# Canonical parameter name -> aliases commonly used by laboratories.
# Add aliases as you encounter new report formats. Short abbreviations can be ambiguous.

MEDICAL_PARAMETERS = {
    # Diabetes / glucose
    "Fasting Blood Glucose": ["fasting blood glucose", "fasting blood sugar", "fasting glucose", "fbs"],
    "Random Blood Glucose": ["random blood glucose", "random blood sugar", "random glucose", "rbs"],
    "HbA1c": ["hba1c", "hb a1c", "glycated haemoglobin", "glycated hemoglobin", "glycosylated haemoglobin", "glycosylated hemoglobin"],
    "Blood Glucose": ["blood glucose", "serum glucose", "glucose"],

    # Lipids
    "Total Cholesterol": ["total cholesterol", "cholesterol total"],
    "HDL Cholesterol": ["hdl cholesterol", "high density lipoprotein", "hdl"],
    "LDL Cholesterol": ["ldl cholesterol", "low density lipoprotein", "ldl"],
    "Triglycerides": ["triglycerides", "triglyceride"],
    "VLDL Cholesterol": ["vldl cholesterol", "very low density lipoprotein"],

    # Renal
    "Creatinine": ["serum creatinine", "creatinine"],
    "Urea": ["blood urea", "serum urea", "urea"],
    "Blood Urea Nitrogen": ["blood urea nitrogen", "bun"],
    "eGFR": ["estimated glomerular filtration rate", "egfr"],
    "Uric Acid": ["serum uric acid", "uric acid"],

    # Liver
    "ALT": ["alanine aminotransferase", "sgpt", "alt"],
    "AST": ["aspartate aminotransferase", "sgot", "ast"],
    "ALP": ["alkaline phosphatase", "alp"],
    "GGT": ["gamma glutamyl transferase", "gamma-gt", "ggt"],
    "Total Bilirubin": ["total bilirubin", "bilirubin total"],
    "Direct Bilirubin": ["direct bilirubin"],
    "Indirect Bilirubin": ["indirect bilirubin"],
    "Albumin": ["serum albumin", "albumin"],
    "Total Protein": ["total protein"],
    "Globulin": ["globulin"],

    # CBC
    "Hemoglobin": ["haemoglobin", "hemoglobin", "hgb"],
    "RBC Count": ["red blood cell count", "red blood cells", "rbc count", "rbc"],
    "WBC Count": ["white blood cell count", "white blood cells", "total leukocyte count", "wbc count", "wbc"],
    "Platelet Count": ["platelet count", "platelets", "thrombocyte count"],
    "Hematocrit": ["haematocrit", "hematocrit", "packed cell volume", "pcv", "hct"],
    "MCV": ["mean corpuscular volume", "mcv"],
    "MCH": ["mean corpuscular haemoglobin", "mean corpuscular hemoglobin", "mch"],
    "MCHC": ["mean corpuscular haemoglobin concentration", "mean corpuscular hemoglobin concentration", "mchc"],
    "RDW": ["red cell distribution width", "rdw"],
    "Neutrophils": ["neutrophils", "neutrophil"],
    "Lymphocytes": ["lymphocytes", "lymphocyte"],
    "Monocytes": ["monocytes", "monocyte"],
    "Eosinophils": ["eosinophils", "eosinophil"],
    "Basophils": ["basophils", "basophil"],

    # Thyroid
    "TSH": ["thyroid stimulating hormone", "thyrotropin", "tsh"],
    "Total T3": ["triiodothyronine", "total t3"],
    "Total T4": ["thyroxine", "total t4"],
    "Free T3": ["free t3", "ft3"],
    "Free T4": ["free t4", "ft4"],

    # Electrolytes
    "Sodium": ["serum sodium", "sodium", "na+"],
    "Potassium": ["serum potassium", "potassium", "k+"],
    "Chloride": ["serum chloride", "chloride", "cl-"],
    "Calcium": ["serum calcium", "calcium"],
    "Magnesium": ["serum magnesium", "magnesium"],
    "Phosphate": ["serum phosphate", "phosphate", "phosphorus"],

    # Vitamins / iron
    "Vitamin D": ["25-hydroxy vitamin d", "25 oh vitamin d", "vitamin d"],
    "Vitamin B12": ["vitamin b12", "cobalamin"],
    "Folate": ["serum folate", "folate", "folic acid"],
    "Iron": ["serum iron", "iron"],
    "Ferritin": ["serum ferritin", "ferritin"],
    "TIBC": ["total iron binding capacity", "tibc"],
    "Transferrin": ["transferrin"],

    # Inflammation / coagulation
    "CRP": ["c-reactive protein", "c reactive protein", "crp"],
    "ESR": ["erythrocyte sedimentation rate", "esr"],
    "Procalcitonin": ["procalcitonin"],
    "Prothrombin Time": ["prothrombin time"],
    "INR": ["international normalized ratio", "inr"],
    "APTT": ["activated partial thromboplastin time", "aptt"],

    # Other common laboratory tests
    "Amylase": ["serum amylase", "amylase"],
    "Lipase": ["serum lipase", "lipase"],
    "LDH": ["lactate dehydrogenase", "ldh"],
    "PSA": ["prostate specific antigen", "psa"],
    "Urine Protein": ["urine protein", "protein urine"],
    "Urine Glucose": ["urine glucose", "glucose urine"],
    "Urine Ketones": ["urine ketones", "ketone bodies"],
}
