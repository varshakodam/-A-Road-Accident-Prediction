import os
import sys
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'a_road_accident_prediction.settings')
try:
    import django
    django.setup()
    from django.template.loader import get_template
    t = get_template('SProvider/Find_Road_Accident_Prediction_Type_Ratio.html')
    print('TEMPLATE FOUND:', t)
except Exception as e:
    import traceback
    traceback.print_exc()
    print('ERROR:', e)
