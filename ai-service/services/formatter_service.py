def format_verified_drug(drug):

    return f"""
Medicine Name: {drug.drugName}

Generic Name: {drug.genericName}

Manufacturer: {drug.manufacturer}

Category: {drug.category}

Dosage: {drug.dosage}

Description:
{drug.description}

Side Effects:
{drug.sideEffects}

Precautions:
{drug.precautions}
"""
