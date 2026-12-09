from fastapi import FastAPI,HTTPException
app=FastAPI(title="Servei de catàleg");products={"LLIBRETA":"Llibreta","BOLIGRAF":"Bolígraf"}
@app.get("/products/{code}")
def get_product(code:str):
 if code not in products:raise HTTPException(404,"El producte no existeix al catàleg.")
 return {"code":code,"name":products[code]}
