from models.extract_entities import extract_entities
sample_invoice = """
Vendor Details
Name: Rodriguez. Figuerasand Sanchez
‘Address819 Johnson Course East William AK74064
@STIN 3BKIEGV837640K208

Contact 361-855:9407

Invoice Number: INVA
Invoice Pate: 2025-04-17
Due ate: 2025-06-01

Line tems
Description ay
Natural CoconutOil-8 Ltr 8
Organic Turmeric 19 kg 19
Organic Turmeric-7 kg 7
Natural CoconutOil-18 Ltr 18
Basmati Rice 1 kg 1

ast betals
Torable Value: 3030884
COST Rate: 140, Amount 424254
ST Rate: 140, Amount 424254
IGSTRate-0, Amount 0

Tol ST-8485.08

Tota Invoice Amount 3878892

“TransportShipping ints
Vehicle Number 1us4 PKDI82
Mode: Air

Shipping Doc Ns Doc: 6483503

Other Fields
Purchase Order Number PO-05641

Unitrice
25233
e179
38738
0583
115027

Total
201864
257401
2182
v4.4
115027

"""

def main():
    try:
        print("Extracting entities...")
        entities = extract_entities(sample_invoice)
        print("Extracted JSON:")
        print(entities)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
