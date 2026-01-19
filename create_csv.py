import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# ===============================
# 50 COUNTRIES DATA
# ===============================
countries_data = [
    ["USA",35000,18000,500,9000,0.40],
    ["Canada",28000,15000,300,8000,0.50],
    ["UK",27000,16000,450,7800,0.35],
    ["Australia",30000,17000,400,8500,0.45],
    ["Germany",8000,12000,200,7000,0.70],
    ["France",12000,14000,250,6500,0.60],
    ["Italy",10000,13000,200,6200,0.65],
    ["Spain",9000,12000,180,6000,0.55],
    ["Netherlands",15000,15000,250,6500,0.50],
    ["Sweden",14000,16000,300,6200,0.45],
    ["Norway",12000,17000,300,6000,0.40],
    ["Finland",13000,15000,300,6200,0.45],
    ["Denmark",16000,16000,300,6500,0.45],
    ["Ireland",20000,16000,350,7200,0.45],
    ["Switzerland",28000,19000,400,7000,0.30],
    ["Austria",11000,14000,250,6300,0.55],
    ["Belgium",13000,14500,250,6400,0.50],
    ["Poland",7000,9000,150,5500,0.65],
    ["Hungary",7500,9500,150,5600,0.60],
    ["CzechRepublic",8000,10000,180,5700,0.60],
    ["Portugal",9000,11000,180,5800,0.60],
    ["Greece",9500,11500,200,5900,0.55],
    ["Japan",18000,14000,250,6800,0.55],
    ["SouthKorea",15000,12000,200,6500,0.60],
    ["China",9000,10000,150,6000,0.65],
    ["Singapore",25000,17000,350,7000,0.40],
    ["Malaysia",8000,9000,120,5500,0.60],
    ["Thailand",8500,9500,120,5600,0.55],
    ["Indonesia",7000,8500,120,5200,0.55],
    ["Vietnam",6500,8000,120,5000,0.60],
    ["Philippines",6000,7800,120,4800,0.55],
    ["Taiwan",12000,13000,200,6200,0.50],
    ["HongKong",20000,18000,350,6500,0.40],
    ["UAE",20000,15000,300,6000,0.35],
    ["SaudiArabia",18000,14000,250,5800,0.40],
    ["Qatar",22000,16000,350,6000,0.35],
    ["Israel",20000,17000,300,6200,0.40],
    ["NewZealand",26000,15000,350,7500,0.50],
    ["Russia",9000,10000,200,5500,0.50],
    ["Turkey",8000,9500,150,5400,0.55],
    ["Mexico",7500,9000,150,5200,0.55],
    ["Brazil",8000,9500,150,5300,0.55],
    ["Argentina",7000,8800,150,5200,0.55],
    ["Romania",6500,8500,120,5000,0.60],
    ["Bulgaria",6000,8200,120,4900,0.60],
    ["Serbia",6200,8300,120,4950,0.60],
    ["Ukraine",6500,8500,150,5000,0.55],
]

countries_df = pd.DataFrame(
    countries_data,
    columns=[
        "country",
        "avg_tuition_usd",
        "avg_living_usd",
        "visa_cost_usd",
        "part_time_income_usd",
        "scholarship_probability"
    ]
)

# ===============================
# 50 FAMOUS UNIVERSITIES
# ===============================
universities_data = [
    ["Harvard University","USA",1,52000,"Yes"],
    ["MIT","USA",2,53000,"Yes"],
    ["Stanford University","USA",3,51000,"Yes"],
    ["University of Toronto","Canada",18,28000,"Yes"],
    ["McGill University","Canada",31,26000,"Yes"],
    ["University of Oxford","UK",4,30000,"Yes"],
    ["University of Cambridge","UK",6,29500,"Yes"],
    ["Imperial College London","UK",8,31000,"Yes"],
    ["University of Melbourne","Australia",14,31000,"Yes"],
    ["Australian National University","Australia",30,30000,"Yes"],
    ["Technical University of Munich","Germany",50,8000,"Yes"],
    ["LMU Munich","Germany",54,8500,"Yes"],
    ["Sorbonne University","France",83,12000,"Yes"],
    ["University of Bologna","Italy",90,10000,"Yes"],
    ["Sapienza University of Rome","Italy",134,9800,"Yes"],
    ["University of Barcelona","Spain",165,9500,"Yes"],
    ["University of Amsterdam","Netherlands",58,15000,"Yes"],
    ["Lund University","Sweden",95,14000,"Yes"],
    ["University of Oslo","Norway",119,12000,"Yes"],
    ["University of Helsinki","Finland",117,13000,"Yes"],
    ["University of Copenhagen","Denmark",82,16000,"Yes"],
    ["Trinity College Dublin","Ireland",98,20000,"Yes"],
    ["ETH Zurich","Switzerland",9,28000,"Yes"],
    ["University of Vienna","Austria",124,11000,"Yes"],
    ["KU Leuven","Belgium",70,13000,"Yes"],
    ["University of Warsaw","Poland",284,7000,"Yes"],
    ["Eotvos Lorand University","Hungary",201,7500,"Yes"],
    ["Charles University","CzechRepublic",248,8000,"Yes"],
    ["University of Lisbon","Portugal",350,9000,"Yes"],
    ["National Technical University of Athens","Greece",347,9500,"Yes"],
    ["University of Tokyo","Japan",23,18000,"Yes"],
    ["Seoul National University","SouthKorea",29,15000,"Yes"],
    ["Tsinghua University","China",15,9000,"Yes"],
    ["National University of Singapore","Singapore",8,25000,"Yes"],
    ["University of Malaya","Malaysia",65,8000,"Yes"],
    ["Chulalongkorn University","Thailand",224,8500,"Yes"],
    ["University of Indonesia","Indonesia",237,7000,"Yes"],
    ["Vietnam National University","Vietnam",801,6500,"Yes"],
    ["University of the Philippines","Philippines",404,6000,"Yes"],
    ["National Taiwan University","Taiwan",77,12000,"Yes"],
    ["University of Hong Kong","HongKong",26,20000,"Yes"],
    ["Khalifa University","UAE",181,20000,"Yes"],
    ["KAUST","SaudiArabia",101,18000,"Yes"],
    ["Qatar University","Qatar",173,22000,"Yes"],
    ["Technion","Israel",83,20000,"Yes"],
    ["University of Auckland","NewZealand",87,26000,"Yes"],
    ["Lomonosov Moscow State University","Russia",75,9000,"Yes"],
    ["Middle East Technical University","Turkey",336,8000,"Yes"],
    ["UNAM","Mexico",93,7500,"Yes"],
]

universities_df = pd.DataFrame(
    universities_data,
    columns=[
        "university",
        "country",
        "world_ranking",
        "tuition_usd",
        "scholarship_available"
    ]
)

# SAVE CSVs
countries_df.to_csv("data/countries_costs.csv", index=False, encoding="utf-8")
universities_df.to_csv("data/universities.csv", index=False, encoding="utf-8")

print("50-country and university CSV files created successfully")
