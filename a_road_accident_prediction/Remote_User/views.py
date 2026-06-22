import os
import re

from django.conf import settings
from django.shortcuts import render, redirect

import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Create your views here.
from Remote_User.models import ClientRegister_Model, road_accident_prediction, detection_ratio, detection_accuracy

def login(request):


    if request.method == "POST" and 'submit1' in request.POST:

        username = request.POST.get('username')
        password = request.POST.get('password')
        try:
            enter = ClientRegister_Model.objects.get(username=username,password=password)
            request.session["userid"] = enter.id

            return redirect('ViewYourProfile')
        except:
            pass

    return render(request,'RUser/login.html')

def Register1(request):

    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        phoneno = request.POST.get('phoneno')
        country = request.POST.get('country')
        state = request.POST.get('state')
        city = request.POST.get('city')
        ClientRegister_Model.objects.create(username=username, email=email, password=password, phoneno=phoneno,
                                            country=country, state=state, city=city)

        return render(request, 'RUser/Register1.html')
    else:
        return render(request,'RUser/Register1.html')

def ViewYourProfile(request):
    userid = request.session['userid']
    obj = ClientRegister_Model.objects.get(id= userid)
    return render(request,'RUser/ViewYourProfile.html',{'object':obj})


def _load_accident_dataset():
    csv_path = os.path.join(settings.BASE_DIR, 'Road_Accidents.csv')
    df = pd.read_csv(csv_path)
    df.rename(columns=lambda c: c.strip(), inplace=True)
    df['Time'] = pd.to_numeric(df['Time'], errors='coerce')
    df['Age'] = pd.to_numeric(df['Age'], errors='coerce')
    return df


def _build_choice_lists(df):
    return {
        'states': sorted(df['State'].dropna().unique()),
        'areas': sorted(df['Area_Name'].dropna().unique()),
        'traffic_violations': sorted(df['Traffic_Rules_Viaolation'].dropna().unique()),
        'vehicle_loads': sorted(df['Vechile_Load'].dropna().unique()),
        'road_classes': sorted(df['Road_Class'].dropna().unique()),
        'road_surfaces': sorted(df['Road_Surface'].dropna().unique()),
        'lighting_conditions': sorted(df['Lighting_Conditions'].dropna().unique()),
        'weather_conditions': sorted(df['Weather_Conditions'].dropna().unique()),
        'person_types': sorted(df['Person_Type'].dropna().unique()),
        'sexes': sorted(df['Sex'].dropna().unique()),
        'vehicle_types': sorted(df['Type_of_Vehicle'].dropna().unique()),
    }


def _build_prediction_model(df):
    training_df = df.copy()
    features = ['State', 'Area_Name', 'Traffic_Rules_Viaolation', 'Vechile_Load',
                'Time', 'Road_Class', 'Road_Surface', 'Lighting_Conditions',
                'Weather_Conditions', 'Person_Type', 'Sex', 'Age', 'Type_of_Vehicle']
    X = training_df[features].fillna('').astype(str)
    X = pd.get_dummies(X)
    y = training_df['Label'].astype(int)

    classifier = DecisionTreeClassifier(random_state=42)
    classifier.fit(X, y)
    return classifier, X.columns


def Predict_Road_Accident_Status(request):
    df = _load_accident_dataset()
    choices = _build_choice_lists(df)
    prediction = None
    selected = {}

    if request.method == 'POST':
        selected = {
            'Reference_Number': request.POST.get('Reference_Number', '').strip(),
            'State': request.POST.get('State', '').strip(),
            'Area_Name': request.POST.get('Area_Name', '').strip(),
            'Traffic_Rules_Viaolation': request.POST.get('Traffic_Rules_Viaolation', '').strip(),
            'Vechile_Load': request.POST.get('Vechile_Load', '').strip(),
            'Time': request.POST.get('Time', '').strip(),
            'Road_Class': request.POST.get('Road_Class', '').strip(),
            'Road_Surface': request.POST.get('Road_Surface', '').strip(),
            'Lighting_Conditions': request.POST.get('Lighting_Conditions', '').strip(),
            'Weather_Conditions': request.POST.get('Weather_Conditions', '').strip(),
            'Person_Type': request.POST.get('Person_Type', '').strip(),
            'Sex': request.POST.get('Sex', '').strip(),
            'Age': request.POST.get('Age', '').strip(),
            'Type_of_Vehicle': request.POST.get('Type_of_Vehicle', '').strip(),
        }

        model, model_columns = _build_prediction_model(df)
        input_df = pd.DataFrame([selected])
        input_df['Time'] = pd.to_numeric(input_df['Time'], errors='coerce').fillna(0)
        input_df['Age'] = pd.to_numeric(input_df['Age'], errors='coerce').fillna(0)
        input_df = input_df.fillna('').astype(str)
        input_df = pd.get_dummies(input_df)
        input_df = input_df.reindex(columns=model_columns, fill_value=0)

        predicted_label = model.predict(input_df)[0]
        prediction = 'Accident' if int(predicted_label) == 1 else 'No Accident'

        road_accident_prediction.objects.create(
            Reference_Number=selected['Reference_Number'],
            State=selected['State'],
            Area_Name=selected['Area_Name'],
            Traffic_Rules_Viaolation=selected['Traffic_Rules_Viaolation'],
            Vechile_Load=selected['Vechile_Load'],
            Time=selected['Time'],
            Road_Class=selected['Road_Class'],
            Road_Surface=selected['Road_Surface'],
            Lighting_Conditions=selected['Lighting_Conditions'],
            Weather_Conditions=selected['Weather_Conditions'],
            Person_Type=selected['Person_Type'],
            Sex=selected['Sex'],
            Age=selected['Age'],
            Type_of_Vehicle=selected['Type_of_Vehicle'],
            SVM=prediction,
        )

    context = {
        'prediction': prediction,
        'selected': selected,
        **choices,
    }
    return render(request, 'RUser/Predict_Road_Accident_Status.html', context)

