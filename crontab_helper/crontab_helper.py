"""
Name: crontab_helper.py
Author: Lawson Fairchild <lawson.fairchild@student.cune.edu>
Description: Prompt the user for the frequency they wish to have the scheduled
    task run, decreasing in interval. Set up a crontab to make the scheduled 
    task happen at the desired frequency.
Date Created 2025.9.20
"""

import subprocess

yearly = None
monthly = None
weekly = None
daily = None
hourly = None
run = True
Check = True

custom = input("Would you like to set a custom date for your command to run? (y/n)\n").lower()
if custom == 'y':
    custom = True
else:
    custom = False

if not custom:
    yearly = input("Would you like your command to run every year? (y/n)\n").lower()
    if yearly == 'y':
        pattern = "@yearly" 
    else:
        monthly = input("Would you like your command to run every month? (y/n)\n").lower()
        if monthly == 'y':
            pattern = "@monthly" 
        else:
            weekly = input("Would you like your command to run every week? (y/n)\n").lower()
            if weekly == 'y':
                pattern = "@weekly" 
            else:
                daily = input("Would you like your command to run every day? (y/n)\n").lower()
                if daily == 'y':
                    pattern = "@daily" 
                else:
                    hourly = input("Would you like your command to run every hour? (y/n)\n").lower()
                    if hourly == 'y':
                        pattern = "@hourly" 
                    else: 
                        run = False
else:
    yearly = input("Which month would you like your command to run? \n(If you want it to run every month leave it blank.)\n(If you want a range of months please format it as follows: XX-XX. EX: 02-11 = FEB - NOV)\n").lower()
    if yearly == "":
        yearly = "*"
    monthly = input("Which day of the month would you like your command to run? \n(If you want it to run every day leave it blank.)\n(If you want a range of days please format it as follows: XX-XX. EX: 01-10)\n").lower()
    if monthly == "":
        monthly = "*"
    weekly = input("Which day of the week would you like your command to run? \n(If you want it to run every day leave it blank.)\n(If you want a range of days please format it as follows: XX-XX. EX: 02-06 = monday - friday)\n").lower()
    if weekly == "":
        weekly = "*"
    daily = input("Which hour would you like your command to run? \n(If you want it to run every hour leave it blank.)\n(If you want a range of hours please format it as follows using the 24 hour format: XX-XX. EX: 00-12 = midnight to noon)\n").lower()
    if daily == "":
        daily = "*"
    hourly = input("Which minute would you like your command to run? \n(If you want it to run every minute leave it blank.)\n(If you want a range of minutes please format it as follows: XX-XX. EX: 00-30)\n").lower()
    if hourly == "":
        hourly = "*"
    
if run and not custom:
    command = input("What command would you like to run?\n")
    bash_command = f"{pattern} {command}"
    print(f"Your cron schedule is {pattern}")
    try:
        subprocess.run("chmod +x command")
        subprocess.run(f'(crontab -l 2>/dev/null; echo "{bash_command}") | crontab -', shell=True, check=True)
    except FileNotFoundError:
        print("The command you entered does not exist.")
elif custom:
    check = True
    if check and hourly != "*":
        if '-' not in hourly:
            if not int(hourly) < 60:
                check = False
        else:
            hourly = hourly.split('-')
            for i in range(len(hourly)):
                if int(hourly[i]) >= 60:
                    check = False
    if check and daily != "*":
        if '-' not in daily:
            if not int(daily) < 24:
                check = False
        else:
            daily = daily.split('-')
            for i in range(len(daily)):
                if int(daily[i]) >= 24:
                    check = False
    if check and weekly != "*":
        if '-' not in weekly:
            if int(weekly) > 6:
                check = False
        else:
            weekly = weekly.split('-')
            for i in range(len(weekly)):
                if int(weekly[i]) > 6:
                    check = False
    if check and monthly != "*":
        if '-' not in monthly:
            if not int(monthly) < 31:
                check = False
        else:
            monthly = monthly.split('-')
            for i in range(len(monthly)):
                if int(monthly[i]) >= 31:
                    check = False
    if check and yearly != "*":
        if '-' not in yearly:
            if not int(yearly) < 12:
                check = False
        else:
            yearly = yearly.split('-')
            for i in range(len(yearly)):
                if int(yearly[i]) >= 12:
                    check = False
    
    if not Check:
        print("One of the values you entered was wrong.\n")
    else:
        schedule = f"{hourly} {daily} {monthly} {yearly} {weekly}"
        command = input("What command would you like to run?\n")
        bash_command = f"{schedule} {command}"
        print(f"Your cron schedule is {schedule}")
        try:
            subprocess.run("chmod +x command")
            subprocess.run(f'(crontab -l 2>/dev/null; echo "{bash_command}") | crontab -', shell=True, check=True)
        except FileNotFoundError:
            print("The command you entered does not exist.")