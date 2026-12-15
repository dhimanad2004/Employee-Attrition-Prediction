from django.shortcuts import render
import pandas as pd
from . models import employee_data,emp_history
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import IntegerField  #these both files for type casting 
from django.db.models.functions import Cast
import warnings
warnings.filterwarnings('ignore', category=UserWarning, module='sklearn')
def home(request):
    # df=pd.read_csv("D__INETPUB_VHOSTS_ajointus.com_httpdocs_Uploads_WA_Fn-UseC_-HR-Employee-Attrition.csv")
    # for i,j in df.iterrows():
    #     employee_data.objects.create(
    #                 Age=j["Age"],
    #                 Attrition=j["Attrition"],
    #                 BusinessTravel=j["BusinessTravel"],
    #                 DailyRate=j["DailyRate"],
    #                 Department=j["Department"],
    #                 DistanceFromHome=j["DistanceFromHome"],
    #                 Education=j["Education"],
    #                 EducationField=j["EducationField"],
    #                 EmployeeCount=j["EmployeeCount"],
    #                 EmployeeNumber=j["EmployeeNumber"],
    #                 EnvironmentSatisfaction=j["EnvironmentSatisfaction"],
    #                 Gender=j["Gender"],
    #                 HourlyRate=j["HourlyRate"],
    #                 JobInvolvement=j["JobInvolvement"],
    #                 JobLevel=j["JobLevel"],
    #                 JobRole=j["JobRole"],
    #                 JobSatisfaction=j["JobSatisfaction"],
    #                 MaritalStatus=j["MaritalStatus"],
    #                 MonthlyIncome=j["MonthlyIncome"],
    #                 MonthlyRate=j["MonthlyRate"],
    #                 NumCompaniesWorked=j["NumCompaniesWorked"],
    #                 Over18=j["Over18"],
    #                 OverTime=j["OverTime"],
    #                 PercentSalaryHike=j["PercentSalaryHike"],
    #                 PerformanceRating=j["PerformanceRating"],
    #                 RelationshipSatisfaction=j["RelationshipSatisfaction"],
    #                 StandardHours=j["StandardHours"],
    #                 StockOptionLevel=j["StockOptionLevel"],
    #                 TotalWorkingYears=j["TotalWorkingYears"],
    #                 TrainingTimesLastYear=j["TrainingTimesLastYear"],
    #                 WorkLifeBalance=j["WorkLifeBalance"],
    #                 YearsAtCompany=j["YearsAtCompany"],
    #                 YearsInCurrentRole=j["YearsInCurrentRole"],
    #                 YearsSinceLastPromotion=j["YearsSinceLastPromotion"],
    #                 YearsWithCurrManager=j["YearsWithCurrManager"]
    #                 )
    

    #getting kpi data using ORM functions 
    #counting number of employee
    total_records = employee_data.objects.count()
   

    #active employee
    active_employee=employee_data.objects.filter(Attrition='No').count()
   

    #non active employee
    non_active=employee_data.objects.filter(Attrition='Yes').count()
    

    #attrition rate
    rate = round((non_active / total_records) * 100) if total_records > 0 else 0
    




    #working with graphs 
    #pie chart demographic breakdown 
    male_working=employee_data.objects.filter(Attrition='No',Gender='Male').values_list().count()
    male_nonworking=employee_data.objects.filter(Attrition='Yes',Gender='Male').values_list().count()
    female_working=employee_data.objects.filter(Attrition='No',Gender='Female').values_list().count()
    female_nonworking=employee_data.objects.filter(Attrition='Yes',Gender='Female').values_list().count()
    


    #bar chart variables(department based attrition)
    dept=employee_data.objects.all().values_list('JobRole',flat=True).distinct() #this will give all the departments 
    
    dict_count={}
    #finding attrition based on the job role using for loop and storing to the dictionary
    for i in  dept:
        data=employee_data.objects.filter(JobRole=i,Attrition='Yes').values_list()#this will save all the data to the rows into data ariable where the job role =i as per iteration
        dict_count[i]=len(data)  #this will save the data in key value pair in the dictionary
    


    #line chart(historical attrition based on year)
    #nakli data for testing only 
    year_labels=[2001,2002,2004]
    active_year_values=[1,2,4]
    terminated_year_values=[2,5,4]


    #years at comany based termination                                                                                   __lte for lessthen equal too
    under_5=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__lte=5,Attrition='No').values_list('YearsAtCompany1',flat=True).count()
    between_6and10=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__range=(6,10),Attrition='No').values_list('YearsAtCompany1',flat=True).count()
    between_11and15=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__range=(11,15),Attrition='No').values_list('YearsAtCompany1',flat=True).count()
    between_16and20=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__range=(16,20),Attrition='No').values_list('YearsAtCompany1',flat=True).count()
    above_20=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__gt=25,Attrition='No').values_list('YearsAtCompany1',flat=True).count()
                                                                                                                          # __gt is greaterthan              
    #annotate will be used to type case and store to the new variable 

    #now getting the list of those employee who are not working
    under_5_terminated=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__lte=5,Attrition='Yes').values_list('YearsAtCompany1',flat=True).count()
    between_6and10_terminated=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__range=(6,10),Attrition='Yes').values_list('YearsAtCompany1',flat=True).count()
    between_11and15_terminated=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__range=(11,15),Attrition='Yes').values_list('YearsAtCompany1',flat=True).count()
    between_16and20_terminated=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__range=(16,20),Attrition='Yes').values_list('YearsAtCompany1',flat=True).count()
    above_20_terminated=employee_data.objects.annotate(YearsAtCompany1=Cast('YearsAtCompany',IntegerField())).filter(YearsAtCompany1__gt=25,Attrition='Yes').values_list('YearsAtCompany1',flat=True).count()


    #age based termination 

    #years at comany based termination                                                                                   __lte for lessthen equal too
    under_20=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__lte=20,Attrition='No').values_list('Age1',flat=True).count()
    between_21and30=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__range=(21,30),Attrition='No').values_list('Age1',flat=True).count()
    between_31and40=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__range=(31,40),Attrition='No').values_list('Age1',flat=True).count()
    between_41and50=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__range=(41,50),Attrition='No').values_list('Age1',flat=True).count()
    above_50=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__gt=50,Attrition='No').values_list('Age1',flat=True).count()
                                                                                                                          # __gt is greaterthan              
    #annotate will be used to type case and store to the new variable 

    #now getting the list of those employee who are not working
    under_20_terminated=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__lte=20,Attrition='Yes').values_list('Age1',flat=True).count()
    between_21and30_terminated=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__range=(21,30),Attrition='Yes').values_list('Age1',flat=True).count()
    between_31and40_terminated=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__range=(31,40),Attrition='Yes').values_list('Age1',flat=True).count()
    between_41and50_terminated=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__range=(41,50),Attrition='Yes').values_list('Age1',flat=True).count()
    above_50_terminated=employee_data.objects.annotate(Age1=Cast('Age',IntegerField())).filter(Age1__gt=50,Attrition='Yes').values_list('Age1',flat=True).count()

    print(under_20_terminated)
  



    return render(request,'home.html',{'total_records':total_records,
                                       'active_employee':active_employee,
                                       'non_active':non_active,
                                       'rate':rate,
                                       'female_working':female_working,
                                       'female_nonworking':female_nonworking,
                                       'male_working':male_working,
                                       'male_nonworking':male_nonworking,
                                       'dict_count':dict_count,
                                       'year_labels':year_labels,
                                       'active_year_values':active_year_values,
                                       'terminated_year_values':terminated_year_values,
                                       'under_5':under_5,
                                       'between_6and10':between_6and10,
                                       'between_11and15':between_11and15,
                                       'between_16and20':between_16and20,
                                       'above_20':above_20,
                                       'under_5_terminated':under_5_terminated,
                                       'between_6and10_terminated':between_6and10_terminated,
                                       'between_11and15_terminated':between_11and15_terminated,
                                       'between_16and20_terminated':between_16and20_terminated,
                                       'above_20_terminated':above_20_terminated,
                                       'under_20':under_20,
                                       'between_21and30':between_21and30,
                                       'between_31and40':between_31and40,
                                       'between_41and50':between_41and50,
                                       'above_50':above_50,
                                       'under_20_terminated':under_20_terminated,
                                       'between_21and30_terminated':between_21and30_terminated,
                                       'between_31and40_terminated':between_31and40_terminated,
                                       'between_41and50_terminated':between_41and50_terminated,
                                       'above_50_terminated':above_50_terminated})


def replace_role(x):   #this function is for the ordinal encoding of the (JobRole column )
    x = str(x)
    if "director" in x or "Director" in x:
        return 0
    elif "Manager" in x or "manager" in x:
        return 1
    elif "Representative" in x or "representative" in x:
        return 2
    elif "Scientist" in x or "scientist" in x:
        return 3
    elif "Technician" in x or "technician" in x:
        return 4
    elif "Executive" in x or "executive" in x:
        return 5
    else:
        return 6

def ai_prediction(request):
    import joblib
    options = {
        'titles': list(employee_data.objects.values_list('JobRole', flat=True).distinct()),
        'marital_statuses': list(employee_data.objects.values_list('MaritalStatus', flat=True).distinct()),
        'overtime_options': ['Yes', 'No'],
        'levels': list(employee_data.objects.values_list('StockOptionLevel', flat=True).distinct()),
        'times': list(employee_data.objects.values_list('TrainingTimesLastYear', flat=True).distinct()),

    }

    prediction = None
    probability=None
    map_pred=None
    

    if request.method=='POST':
        label_encoder=joblib.load("ml_model/label_encoder.joblib")  #this is the label encoding 
        std_scale=joblib.load("ml_model/std_scale.joblib")
        rf_model=joblib.load("ml_model/rf_hyper.joblib")

        # 1 creating dataframe from form data
        data=pd.DataFrame([request.POST.dict()])

        #GETTING THE EMP ID
        employee_id = request.POST.get('emp_id')
        #DROPPING EMPLOYEE ID FROM THE INPUT DATAFRAME
        data.drop(['emp_id'],axis=1,inplace=True,errors='ignore')
        data.drop(['csrfmiddlewaretoken'],axis=1, inplace=True, errors='ignore')    #deleting the csrf token from the dataframe 

        #coverting the numerical col to int or float from string
        numeric_cols = ['Age', 'DistanceFromHome', 'MonthlyIncome', 'StockOptionLevel', 
                        'TotalWorkingYears', 'YearsInCurrentRole', 'YearsWithCurrManager', 
                        'EnvironmentSatisfaction', 'JobSatisfaction']

        for col in numeric_cols:
            if col in data.columns:
                data[col] = pd.to_numeric(data[col]).fillna(0)    #if nothing is entered then it will print the 0 instead of null value
        # 2 getting missing column here form the data set or deriving them or taking the default value 

        #-------------monthly income
        if 'MonthlyIncome' in data.columns:
            income=data['MonthlyIncome'].iloc[0]
        else:
            income = 50000

        #-------------getting total working years  (correction)
        if 'TotalWorkingYears' in data.columns:
            service_years=data['TotalWorkingYears'].iloc[0]  #iloc0 to get the data at the first index
        else:
            service_years=0

        #-----------role
        job_role = request.POST.get('JobRole', '')

        #calculating daily rate from income 
        daily_rate=income/22
        data['DailyRate']=round(daily_rate,2)

        #years at company 
        data['YearsAtCompany']=service_years

        #------------job level (formula baseed on income )
        if income < 30000:
            data['JobLevel']=1
        elif income <60000:
            data['JobLevel']=2
        elif income <100000:
            data['JobLevel']=3
        elif income < 150000:
            data['JobLevel']=4
        else:
            data['JobLevel']=5

       #--------------this for job involvement

        if "Manager" in job_role or "Director" in job_role:
            job_involvement = 4
        elif "Representative" in job_role or "Scientist" in job_role:
            job_involvement = 3
        elif "Technician" in job_role or "Executive" in job_role:
            job_involvement = 2
        else:
            job_involvement = 3  # default

        data['JobInvolvement'] = job_involvement



        #3 applying mapping and custom  (ordinal enccoding to the data set)
        #ordinal encoding 
        overtime_mapping = {"No": 0, "Yes": 1}
        marital_mapping = {'Single': 0, 'Married': 1, 'Divorced': 2}

        if 'OverTime' in data.columns:
            data['OverTime'] = data['OverTime'].map(overtime_mapping)
        if 'MaritalStatus' in data.columns:
            data['MaritalStatus'] = data['MaritalStatus'].map(marital_mapping)
        if 'JobRole' in data.columns:
            data['JobRole'] = data['JobRole'].apply(replace_role)

        #4 label encoding using the object 
        label_encoded_columns=['BusinessTravel', 'Department', 'EducationField', 'Gender'] 

        for col in label_encoded_columns:  #applying the label encoding
            if col in data.columns:
                data[col]=label_encoder.transform(data[col])


        #5 reordering the column get by the frontend with the exact order required for model
        expected_column_order=['OverTime', 'MaritalStatus', 'JobRole', 'Age', 'DailyRate',
       'DistanceFromHome', 'EnvironmentSatisfaction', 'JobInvolvement',
       'JobLevel', 'JobSatisfaction', 'MonthlyIncome', 'StockOptionLevel',
       'TotalWorkingYears', 'TrainingTimesLastYear', 'WorkLifeBalance',
       'YearsAtCompany', 'YearsInCurrentRole', 'YearsWithCurrManager']

        #reordering 
        data=data[expected_column_order] #this will reorder the columns


        #6 applying scaling on the data 
        scaled_data=std_scale.transform(data)

        #7 making prediction with the final model
        prediction=rf_model.predict(scaled_data)

        #8 saving the prediction data to the history table (page)
        history_entry = {key: request.POST.get(key) for key in request.POST if key != 'csrfmiddlewaretoken'}
        history_entry['Prediction'] = prediction


        # mappig prdictinos
        if prediction == 1:
            map_pred="The Employee Likely to Leave"
        else:
            map_pred="the Employee May Stay"


        #finding the probability of attrition 
        probability = rf_model.predict_proba(scaled_data)[0][1]
        

        if probability >= 0.25:
            prediction = 'High Risk'
        else:
            prediction = 'Low Risk'

        probability = round(probability * 100, 2)





        #9 saving the records
        emp_history.objects.create(
            emp_id=employee_id,
            Age=request.POST.get('Age', ''),
            MaritalStatus=request.POST.get('MaritalStatus', ''),
            OverTime=request.POST.get('OverTime', ''),
            JobRole=request.POST.get('JobRole', ''),
            StockOptionLevel=request.POST.get('StockOptionLevel', ''),
            MonthlyIncome=request.POST.get('MonthlyIncome', ''),
            Attrition=map_pred,
        )




    return render(request,'ai_prediction.html',
        {
        'options': options,
        'prediction': map_pred, 
        'probability':probability,     
        'form_data': request.POST if request.method == 'POST' else {},
        })




def employes(request):
    #base case when we display all the data 
    data=emp_history.objects.all().values()

    #function for the search filter
    status_filter=request.GET.get('status','')
    search_query=request.GET.get('search','')
    
    if status_filter:
        #for seach 
        data=emp_history.objects.filter(Attrition=status_filter).values()

    if search_query:
        #for search by department or id
        data=emp_history.objects.filter(JobRole=search_query).values()


    return  render(request,'employes.html',{'historical_data':data,
                                            'status_filter':status_filter,
                                            'search_query':search_query})   #historical data is the name of the history table where the data will be stored





def department_trends(request):
    trends=[]

    #this is the  function where we show the department wise attrition trends based on year at company
    year_filter=request.GET.get('year','')  #this is to take the input from the frontend

    #get different YearsAtCompany values
    years=employee_data.objects.values_list('YearsAtCompany',flat=True).distinct()
    years = sorted(years, key=int)
    

    #getting all the departments
    roles=employee_data.objects.values_list(
        'JobRole',
        flat=True
    ).distinct()   #this will give us list of all the departments

    #getting the trends 
    for role in roles:
        #get employee of this department
        dept_data=employee_data.objects.filter(
            JobRole=role
        )

        if year_filter:
            dept_data=dept_data.filter(
                YearsAtCompany=year_filter
            )

        #getting total records from this data 
        total_employees = dept_data.count()
        #Active employee out of total
        active_count=dept_data.filter(Attrition='No').count()
        #employee who left
        terminated_count=dept_data.filter(Attrition='Yes').count()

        #dept wise attrition percentage
        if total_employees > 0:
            attrition_rate = round((terminated_count / total_employees) * 100,2)
        else:
            attrition_rate = 0

        #srtoring department result in the dictionary
        trends.append({
            'department_name': role,
            'total_employees': total_employees,
            'active_count': active_count,
            'terminated_count': terminated_count,
            'attrition_rate': attrition_rate
        })



    return render(request,'department_trends.html',{'trends':trends,
                                                    'year':years,
                                                    'year_filter':year_filter
                                                    })
# Create your views here.


#this is the fucntion to get the data into the table fromt he data set into the model fiel (API))
def employee_data_insert(request):
    df=pd.read_csv("D__INETPUB_VHOSTS_ajointus.com_httpdocs_Uploads_WA_Fn-UseC_-HR-Employee-Attrition.csv")
    for i,j in df.iterrows():
                employee_data.objects.create(
                     Age=j["Age"],
                     Attrition=j["Attrition"],
                     BusinessTravel=j["BusinessTravel"],
                     DailyRate=j["DailyRate"],
                     Department=j["Department"],
                     DistanceFromHome=j["DistanceFromHome"],
                     Education=j["Education"],
                     EducationField=j["EducationField"],
                     EmployeeCount=j["EmployeeCount"],
                     EmployeeNumber=j["EmployeeNumber"],
                     EnvironmentSatisfaction=j["EnvironmentSatisfaction"],
                     Gender=j["Gender"],
                     HourlyRate=j["HourlyRate"],
                     JobInvolvement=j["JobInvolvement"],
                     JobLevel=j["JobLevel"],
                     JobRole=j["JobRole"],
                     JobSatisfaction=j["JobSatisfaction"],
                     MaritalStatus=j["MaritalStatus"],
                     MonthlyIncome=j["MonthlyIncome"],
                     MonthlyRate=j["MonthlyRate"],
                     NumCompaniesWorked=j["NumCompaniesWorked"],
                     Over18=j["Over18"],
                     OverTime=j["OverTime"],
                     PercentSalaryHike=j["PercentSalaryHike"],
                     PerformanceRating=j["PerformanceRating"],
                     RelationshipSatisfaction=j["RelationshipSatisfaction"],
                     StandardHours=j["StandardHours"],
                     StockOptionLevel=j["StockOptionLevel"],
                     TotalWorkingYears=j["TotalWorkingYears"],
                     TrainingTimesLastYear=j["TrainingTimesLastYear"],
                     WorkLifeBalance=j["WorkLifeBalance"],
                     YearsAtCompany=j["YearsAtCompany"],
                     YearsInCurrentRole=j["YearsInCurrentRole"],
                     YearsSinceLastPromotion=j["YearsSinceLastPromotion"],
                     YearsWithCurrManager=j["YearsWithCurrManager"]
                     )
    return JsonResponse({"message":"success"})

def employee_data_delete(request):
    employee_data.objects.all().delete()

    return JsonResponse({
        'message': 'Employee data deleted successfully'
    })



#using post to get the username 
@csrf_exempt    #exempt mean bypass the token if we dont know this other wise evertoken is different soo we have to see it in browser at cookies
def get_username(request):
     print(request.POST)
     return JsonResponse({'message':'successed in getting username uusing POST'})

