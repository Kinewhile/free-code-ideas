from bs4 import BeautifulSoup
import requests
import csv
from itertools import zip_longest
job_title_list=[]
location_list=[]
company_name_list=[]
skills_list=[]



result = requests.get("https://wuzzuf.net/search/jobs?q=python")
scr = result.content
soup=BeautifulSoup(scr, 'lxml')

job_title = soup.find_all("a",{"class":"css-o171kl"})
location = soup.find_all("span",{"class":"css-16x61xq"})
company_name = soup.find_all("a",{"class":"css-ipsyv7"})
skills = soup.find_all("div",{"class":"css-o171kl"})

for i in range(len(job_title)):
    job_title_list.append(job_title[1].text)

for i in range(len(location)):
    location_list.append(location[1].text)

for i in range(len(company_name)):
    company_name_list.append(company_name[1].text)

for i in range(len(skills)):
    skills_list.append(skills[1].text)

file_list = [job_title_list,company_name_list,location_list,skills_list]
compress = zip_longest(*file_list)
print(job_title,"\n",location_list,"\n",company_name,"\n",skills_list)
# with open ("job_of_wuzzuf.csv","w") as file:
#     wr=csv.writer(file)
#     wr.writerow(["job title","company name", "location", "skills"])
#     for i in range(len(job_title_list)):
#         wr.writerow([job_title_list[i],company_name_list[i],location_list[i],skills_list[i]])