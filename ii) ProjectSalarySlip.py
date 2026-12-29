# EMPLOY SALLARY SLIP :-

Employname = input("Enploy Name :")
Basicsalary = int(input("Basic Sallary :"))
Bonusammount = int(input("Bonus Ammount :"))
Taxpercentage = int(input("Tax Percentage :"))

GrossSallary = (Basicsalary + Bonusammount)
Taxamount = (GrossSallary * Taxpercentage) / 100
Netsalary = GrossSallary - Taxamount

print("Gross Salary :",GrossSallary)
print("Tax Ammount :",Taxamount) 
print("Netsalary :",Netsalary )