name = "jus d'orange"
unit_price = 6.99
stock = 1000
print("Le produit s'appele", name,", son prix est de ",unit_price,"€ et nous avons", stock, "exemplaires")
new_stock = int(input("Combien d'exemplaire souhaitez-vous commander ?"))
stock = new_stock + stock