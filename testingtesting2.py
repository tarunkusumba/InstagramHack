import requests
import json
from datetime import datetime
from bs4 import BeautifulSoup

#time = int(datetime.now().timestamp())
#print(time)


def login():
    s = requests.Session()
    payload1 = {
        'email': 'gjaivardhan@gmail.com',
        'encpass': f'#PWD_BROWSER:0:1658269083:Jaivardhan@0707'
    }

    payload2 = {
        'email': 'gjaivardhan@gmail.com',
        'encpass': f'#PWD_BROWSER:0:1658269083:Jaivardhan@0707'
    }

    res1 = s.post('https://www.facebook.com/login/device-based/regular/login/?login_attempt=1&next=https%3A%2F%2Fwww.facebook.com%2Fdialog%2Foauth%3Fclient_id%3D124024574287414%26redirect_uri%3Dhttps%253A%252F%252Fwww.instagram.com%252Faccounts%252Fsignup%252F%26state%3D%257B%2522fbLoginKey%2522%253A%25227oat41z0oybz1p786xkukj3i8nqv6a11jvxzku2jd4z61nrkhmh%2522%252C%2522fbLoginReturnURL%2522%253A%2522%252Ffxcal%252Fdisclosure%252F%253Fnext%253D%25252F%2522%257D%26scope%3Demail%26response_type%3Dcode%252Cgranted_scopes%26locale%3Den_US%26ret%3Dlogin%26fbapp_pres%3D0%26logger_id%3Dce807827-ddf5-4c2a-9c56-bc8e9a37ca08%26tp%3Dunspecified%26cbt%3D1658266105132&lwv=101', data=payload1)
    res2 = s.post('https://www.facebook.com/login/device-based/regular/login/?login_attempt=1&next=https%3A%2F%2Fwww.facebook.com%2Fdialog%2Foauth%3Fclient_id%3D124024574287414%26redirect_uri%3Dhttps%253A%252F%252Fwww.instagram.com%252Faccounts%252Fsignup%252F%26state%3D%257B%2522fbLoginKey%2522%253A%25227oat41z0oybz1p786xkukj3i8nqv6a11jvxzku2jd4z61nrkhmh%2522%252C%2522fbLoginReturnURL%2522%253A%2522%252Ffxcal%252Fdisclosure%252F%253Fnext%253D%25252F%2522%257D%26scope%3Demail%26response_type%3Dcode%252Cgranted_scopes%26locale%3Den_US%26ret%3Dlogin%26fbapp_pres%3D0%26logger_id%3Dce807827-ddf5-4c2a-9c56-bc8e9a37ca08%26tp%3Dunspecified%26cbt%3D1658266105132&lwv=101',data=payload2)

    response1 = res1.text
    response2 = res2.text

    print(res1.headers)
    print(res1.elapsed)
    print(res1.history)
    print(res1.__attrs__)


    if response1 == response2:
        print("yes")

    return s


session = login()
