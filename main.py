import pandas as pd
import matplotlib.pyplot as plt
countL=0
countC=0
count_young_adults=0
count_adults=0
count_middle_aged=0
count_older_adults=0
count_seniors=0
count_young_adults_leave=0
count_adults_leave=0
count_middle_aged_leave=0
count_older_adults_leave=0
count_seniors_leave=0
count_female_leave=0
count_male_leave=0
count_germany_leave=0
count_spain_leave=0
count_france_leave=0
count_tenure1=0
count_tenure2=0
count_tenure3=0
count_tenure4=0
count_tenure1_leave=0
count_tenure2_leave=0
count_tenure3_leave=0
count_tenure4_leave=0
count_balance1=0
count_balance2=0
count_balance3=0
count_balance4=0
count_balance5=0
count_balance1_leave=0
count_balance2_leave=0
count_balance3_leave=0
count_balance4_leave=0
count_balance5_leave=0
nop1_count=0
nop2_count=0
nop3_count=0
nop4_count=0
nop1_count_leave=0
nop2_count_leave=0
nop3_count_leave=0
nop4_count_leave=0
creditscore1_count=0
creditscore2_count=0
creditscore3_count=0
creditscore4_count=0
creditscore5_count=0
creditscore1_count_leave=0
creditscore2_count_leave=0
creditscore3_count_leave=0
creditscore4_count_leave=0
creditscore5_count_leave=0
Activemember1_count=0
Activemember0_count=0
Activemember1_count_leave=0
Activemember0_count_leave=0
Estimatedsalary1_count=0
Estimatedsalary2_count=0
Estimatedsalary3_count=0
Estimatedsalary4_count=0
Estimatedsalary1_leave_count=0
Estimatedsalary2_leave_count=0
Estimatedsalary3_leave_count=0
Estimatedsalary4_leave_count=0
customer_details=pd.read_csv("European_bank.csv")
customer_details.drop(columns=["Year","Surname"],inplace=True)
customer_details.drop_duplicates(inplace=True)
for i in customer_details['Exited']:
    if i==1:
        countL =countL+1
    else:
        countC = countC +1
customer_leave=countL
customer_continue=countC
print(customer_leave)
print(customer_continue)
percentage_leave=(customer_leave/10000)*100
percentage_continue=(customer_continue/10000)*100
print(percentage_leave)
print(percentage_continue)
print(f"minimum age is {customer_details['Age'].min()}")
print(f"maximum age is {customer_details['Age'].max()}")
print(f"average  age is {customer_details['Age'].mean()}")
print(f"median of age is {customer_details['Age'].median()}")
for i in customer_details['Age']:
    if i>=18 and i<=27:
        count_young_adults +=1
    elif i>=28 and i<=37:
        count_adults += 1
    elif i>=38 and i<=57:
        count_middle_aged += 1
    elif i>=58 and i<=67:
        count_older_adults += 1
    elif i>=68 and i<=92:
        count_seniors += 1
    else:
        print("There is no customer with this age in the bank")
for index,i in enumerate(customer_details['Age']):
    if i>=18 and i<=27:
            if customer_details['Exited'].iloc[index]==1:
                 
                 count_young_adults_leave  +=1
                 churn_rate_young_adults=(count_young_adults_leave/count_young_adults )*100
    elif i>=28 and i<=37:
        if customer_details['Exited'].iloc[index]==1:
             count_adults_leave += 1
             churn_rate_adults=(count_adults_leave /count_adults )*100
    elif i>=38 and i<=57:
        if customer_details['Exited'].iloc[index]==1:
             count_middle_aged_leave += 1
             churn_rate_middle_aged=(count_middle_aged_leave /count_middle_aged)*100
    elif i>=58 and i<=67:
        if customer_details['Exited'].iloc[index]==1:
                 
             count_older_adults_leave += 1
             churn_rate_older_adults=( count_older_adults_leave /count_older_adults)*100
        
    elif i>=68 and i<=92:
        if customer_details['Exited'].iloc[index]==1:
             count_seniors_leave += 1
             churn_rate_seniors=( count_seniors_leave/count_seniors)*100
    else:
        print("There is no customer with this age in the bank")

for i in customer_details['Gender']:
    if i=="Female":

       female_customers = customer_details[
       customer_details['Gender'] == 'Female'
      ]
       count_female = len(female_customers)
       count_female_leave = (female_customers['Exited'] == 1).sum()
       churn_rate_female = (count_female_leave / count_female) * 100
    elif i == "Male":
        male_customers = customer_details[
        customer_details['Gender'] == 'Male'
        ]
        count_male = len(male_customers)
        count_male_leave = (male_customers['Exited'] == 1).sum()
        churn_rate_male = (count_male_leave / count_male) * 100
    else:
        print("There is no customer with this gender in the bank")
for i in customer_details['Geography']:
    if i=="Germany":
        germany_customers=customer_details[customer_details['Geography'] == 'Germany']
        count_germany = len(germany_customers)
        count_germany_leave = (germany_customers['Exited'] == 1).sum()
        churn_rate_germany = (count_germany_leave / count_germany) * 100
    elif i == "Spain":
        spain_customers = customer_details[
            customer_details['Geography'] == 'Spain'
        ]
        count_spain = len(spain_customers)
        count_spain_leave = (spain_customers['Exited'] == 1).sum()
        churn_rate_spain = (count_spain_leave / count_spain) * 100
    elif i == "France":
        france_customers = customer_details[
            customer_details['Geography'] == 'France'
        ]
        count_france = len(france_customers)
        count_france_leave = (france_customers['Exited'] == 1).sum()
        churn_rate_france = (count_france_leave / count_france) * 100
    else:
        print("There is no customer with this geography in the bank")
for i in customer_details['Tenure']:
    if i>=0 and i<=2:
        count_tenure1 += 1
    elif i>=3 and i<=5:
        count_tenure2 += 1
    elif i>=6 and i<=7:
        count_tenure3 += 1
    elif i>=8 and i<=10:
        count_tenure4 +=1
    else:
        print("There is no customer with this tenure in the bank")
for index,i in enumerate(customer_details['Tenure']):
    if i>=0 and i<=2:
            if customer_details['Exited'].iloc[index] ==1:
                count_tenure1_leave += 1
            churn_rate_tenure1=(count_tenure1_leave/count_tenure1)*100
                
    elif i>=3 and i<=5:
        if customer_details['Exited'].iloc[index] ==1:
                count_tenure2_leave += 1
        churn_rate_tenure2=(count_tenure2_leave/count_tenure2)*100   
    elif i>=6 and i<=7:
        if customer_details['Exited'].iloc[index] ==1:
                count_tenure3_leave += 1
        churn_rate_tenure3=(count_tenure3_leave/count_tenure3)*100
        
    elif i>=8 and i<=10:
        if customer_details['Exited'].iloc[index] ==1:
                count_tenure4_leave += 1
        churn_rate_tenure4=(count_tenure4_leave/count_tenure4)*100
    else: 
        print("There is no customer with this tenure in the bank")
for i in customer_details['Balance']:
     if i>=0.0 and i<=50000.0:
          count_balance1 += 1
     elif i>50000.0 and i<=100000.0:
          count_balance2 += 1
     elif i>100000.0 and i<=150000.0:
          count_balance3 += 1
     elif i>150000.0 and i<=200000.0:
          count_balance4 += 1
     elif i>200000.0 and i<=250000.0:
          count_balance5 += 1
     else:
          print("There is no customer with this balance in the bank")
for index,i in enumerate(customer_details['Balance']):
     if i>=0.0 and i<=50000.0:
               if customer_details['Exited'].iloc[index]==1:
                    count_balance1_leave +=1
               churn_rate_balance1=(count_balance1_leave/count_balance1)*100
               
     elif i>50000.0 and i<=100000.0:
               if customer_details['Exited'].iloc[index]==1:
                                count_balance2_leave +=1
               churn_rate_balance2=(count_balance2_leave/count_balance2)*100
     elif i>100000.0 and i<=150000.0:
               if customer_details['Exited'].iloc[index]==1:
                                count_balance3_leave +=1
               churn_rate_balance3=(count_balance3_leave/count_balance3)*100
     elif i>150000.0 and i<=200000.0:
               if customer_details['Exited'].iloc[index]==1:
                                count_balance4_leave +=1
               churn_rate_balance4=(count_balance4_leave/count_balance4)*100
     elif i>200000.0 and i<=250000.0:
               if customer_details['Exited'].iloc[index]==1:
                                count_balance5_leave +=1
               churn_rate_balance5=(count_balance5_leave/count_balance5)*100
     else:
               print("There is no customer with this balance in the bank")
for i in customer_details['NumOfProducts']:
      if i==1:
            nop1_count += 1
      elif i==2:
            nop2_count +=1
      elif i==3:
            nop3_count += 1
      elif i==4:
            nop4_count += 1
      else:
            print("there is no customer with this number of products in the bank")
for index,i in enumerate(customer_details['NumOfProducts']):
      if i==1:
            if customer_details['Exited'].iloc[index]==1:
                  nop1_count_leave += 1
            churn_rate_nop1=(nop1_count_leave/nop1_count)*100
      elif i==2:
            if customer_details['Exited'].iloc[index]==1:
                  nop2_count_leave += 1
            churn_rate_nop2=(nop2_count_leave/nop2_count)*100
      elif i==3:
            if customer_details['Exited'].iloc[index]==1:
                  nop3_count_leave += 1
            churn_rate_nop3=(nop3_count_leave/nop3_count)*100
      elif i==4:
            if customer_details['Exited'].iloc[index]==1:
                  nop4_count_leave += 1
            churn_rate_nop4=(nop4_count_leave/nop4_count)*100
      else:
            print("there is no customer with this number of products in the bank")
for i in customer_details['CreditScore']:
      if i>=350 and i<=450:
            creditscore1_count += 1
      elif i>=451 and i<=550:
            creditscore2_count += 1
      elif i>=551 and i<=650:
            creditscore3_count += 1
      elif i>=651 and i<=750:
            creditscore4_count += 1
      elif i>=751 and i<=850:
            creditscore5_count += 1
      else:
            print("the person with this creditscore is not there")
for index,i in enumerate(customer_details['CreditScore']):
      if i>=350 and i<=450:
            if customer_details['Exited'].iloc[index]==1: 
                creditscore1_count_leave += 1
            churn_rate_creditscore1=(creditscore1_count_leave/creditscore1_count)*100
      elif i>=451 and i<=550:
             if customer_details['Exited'].iloc[index]==1:
                creditscore2_count_leave += 1
             churn_rate_creditscore2=(creditscore2_count_leave/creditscore2_count)*100
      elif i>=551 and i<=650:
             if customer_details['Exited'].iloc[index]==1:  
                creditscore3_count_leave += 1
             churn_rate_creditscore3=(creditscore3_count_leave/creditscore3_count)*100
      elif i>=651 and i<=750:
             if customer_details['Exited'].iloc[index]==1:    
                creditscore4_count_leave += 1
             churn_rate_creditscore4=(creditscore4_count_leave/creditscore4_count)*100
      elif i>=751 and i<=850:
             if customer_details['Exited'].iloc[index]==1:
                creditscore5_count_leave += 1
             churn_rate_creditscore5=(creditscore5_count_leave/creditscore5_count)*100
      else:
            print("the person with this creditscore is not there")
for i in customer_details['IsActiveMember']:
      if i==1:
            Activemember1_count += 1
      elif i==0:
            Activemember0_count += 1
      else:
            print("not possible")
for index,i in enumerate(customer_details['IsActiveMember']):
      if i==1:
        if customer_details['Exited'].iloc[index]==1:
              Activemember1_count_leave += 1
        churn_rate_Activemember1=(Activemember1_count_leave/Activemember1_count)*100
      elif i==0:
        if customer_details['Exited'].iloc[index]==1:
              Activemember0_count_leave += 1
        churn_rate_Activemember0=(Activemember0_count_leave/Activemember0_count)*100
      else:
            print("not possible") 
for i in customer_details['EstimatedSalary']:
      if i>=11.58 and i<=50000:
            Estimatedsalary1_count += 1
      elif i>=50001 and i<=100000:
            Estimatedsalary2_count += 1
      elif i>=100001 and i<=150000:
            Estimatedsalary3_count += 1
      elif i>=150001 and i<=200000:
            Estimatedsalary4_count += 1
      else:
            print("there is no customer with  this estimated salary")
for index,i in enumerate(customer_details['EstimatedSalary']):
      if i>=11.58 and i<=50000:
            if customer_details['Exited'].iloc[index]==1: 
                Estimatedsalary1_leave_count += 1
            churn_rate_Estimatedsalary1=(Estimatedsalary1_leave_count/Estimatedsalary1_count)*100
      elif i>=50001 and i<=100000:
            if customer_details['Exited'].iloc[index]==1:
                Estimatedsalary2_leave_count += 1
            churn_rate_Estimatedsalary2=(Estimatedsalary2_leave_count/Estimatedsalary2_count)*100
      elif i>=100001 and i<=150000:
            if customer_details['Exited'].iloc[index]==1:
                Estimatedsalary3_leave_count += 1
            churn_rate_Estimatedsalary3=(Estimatedsalary3_leave_count/Estimatedsalary3_count)*100
      elif i>=150001 and i<=200000:
            if customer_details['Exited'].iloc[index]==1:  
                Estimatedsalary4_leave_count += 1
            churn_rate_Estimatedsalary4=(Estimatedsalary4_leave_count/Estimatedsalary4_count)*100
      else:
            print("there is no customer with  this estimated salary")               

fig, axes = plt.subplots(5, 2, figsize=(13, 26))

fig.suptitle(
    "Customer Churn Analysis",
    fontsize=17,
    fontweight="bold"
)

axes = axes.flatten()

# 1. Age distribution
x1 = ["18-27", "28-37", "38-57", "58-67", "68-92"]
y1 = [count_young_adults, count_adults, count_middle_aged,
      count_older_adults, count_seniors]

axes[0].bar(x1, y1, color="orange")
axes[0].set_title("Age Distribution")
axes[0].set_ylabel("Number of Customers")

# 2. Churn based on age
y2 = [churn_rate_young_adults, churn_rate_adults,
      churn_rate_middle_aged, churn_rate_older_adults,
      churn_rate_seniors]

axes[1].bar(x1, y2, color="brown")
axes[1].set_title("Churn Rate by Age")
axes[1].set_ylabel("Churn Rate (%)")

# 3. Gender
x3 = ["Male", "Female"]
y3 = [churn_rate_male, churn_rate_female]

axes[2].barh(x3, y3, color=["blue", "green"])
axes[2].set_title("Churn Rate by Gender")
axes[2].set_xlabel("Churn Rate (%)")

# 4. Geography
y4 = [churn_rate_germany, churn_rate_spain, churn_rate_france]

axes[3].pie(
    y4,
    labels=["Germany", "Spain", "France"],
    autopct="%1.1f%%",
    startangle=90,
    labeldistance=1.3,
    pctdistance=0.65,
    textprops={"fontsize": 8}
)
axes[3].set_title("Churn Rate by Geography")


# 5. Tenure
x5 = ["0-2", "3-5", "6-7", "8-10"]
y5 = [churn_rate_tenure1, churn_rate_tenure2,
      churn_rate_tenure3, churn_rate_tenure4]

axes[4].bar(x5, y5, color="purple")
axes[4].set_title("Churn Rate by Tenure")
axes[4].set_ylabel("Churn Rate (%)")

# 6. Balance
x6 = ["0-50k", "50-100k", "100-150k", "150-200k", "200-250k"]
y6 = [churn_rate_balance1, churn_rate_balance2,
      churn_rate_balance3, churn_rate_balance4,
      churn_rate_balance5]

axes[5].bar(x6, y6, color="gold")
axes[5].set_title("Churn Rate by Balance")
axes[5].set_ylabel("Churn Rate (%)")

# 7. Number of Products
x7 = [1, 2, 3, 4]
y7 = [churn_rate_nop1, churn_rate_nop2,
      churn_rate_nop3, churn_rate_nop4]

axes[6].bar(x7, y7, color="blue")
axes[6].set_title("Churn Rate by Products")
axes[6].set_xlabel("Number of Products")
axes[6].set_ylabel("Churn Rate (%)")

# 8. Credit Score
x8 = ["350-450", "451-550", "551-650",
      "651-750", "751-850"]
y8 = [churn_rate_creditscore1, churn_rate_creditscore2,
      churn_rate_creditscore3, churn_rate_creditscore4,
      churn_rate_creditscore5]

axes[7].bar(x8, y8, color="violet")
axes[7].set_title("Churn Rate by Credit Score")
axes[7].set_ylabel("Churn Rate (%)")

#
x9 = ["Active", "Inactive"]
y9 = [churn_rate_Activemember1, churn_rate_Activemember0]

axes[8].bar(x9, y9, color="black")
axes[8].set_title("Churn Rate by Member Status")
axes[8].set_ylabel("Churn Rate (%)")


x10 = ["0-50k", "50-100k", "100-150k", "150-200k"]
y10 = [churn_rate_Estimatedsalary1, churn_rate_Estimatedsalary2,
       churn_rate_Estimatedsalary3, churn_rate_Estimatedsalary4]
axes[9].bar(x10, y10, color="red")
axes[9].set_title("Churn Rate by Salary")
axes[9].set_ylabel("Churn Rate (%)")
for ax in axes:
    ax.tick_params(axis="x", labelsize=8, rotation=25)
    ax.tick_params(axis="y", labelsize=9)
    ax.set_title(ax.get_title(), fontsize=10, pad=10)
fig.subplots_adjust(
    left=0.10,
    right=0.96,
    top=0.93,
    bottom=0.07,
    hspace=1.45,
    wspace=0.30
)

plt.show()
plt.show()
