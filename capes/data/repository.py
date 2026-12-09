"""Capa d'accés a dades: registre només en memòria."""
orders=[]
def add(order): orders.append(order); return order
def all_orders(): return list(orders)
