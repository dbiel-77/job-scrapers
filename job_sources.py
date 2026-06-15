from dataclasses import dataclass

@dataclass
class JobSource:
    province: str
    name: str
    url: str
    category: str = "government"
    notes: str = ""

SOURCES = [
    JobSource(province="Alberta", name="Alberta General Government Jobs", url="https://www.alberta.ca/government-of-alberta-jobs", notes="Provincial public service jobs and student opportunities"),
    JobSource(province="British Columbia", name="BC Featured Careers", url="https://www2.gov.bc.ca/gov/content/careers-myhr/job-seekers/featured-careers", notes="Provincial jobs resource and featured postings"),
    JobSource(province="Manitoba", name="Manitoba Government Job Search", url="https://jobsearch.gov.mb.ca/search.action", notes="Manitoba public service search portal"),
    JobSource(province="New Brunswick", name="NB Government Competitions", url="https://www.ere.gnb.ca/competition.aspx", notes="New Brunswick government job competitions"),
    JobSource(province="Newfoundland and Labrador", name="NL Working With Us", url="https://www.gov.nl.ca/exec/tbs/working-with-us/", notes="NL provincial government careers information"),
    JobSource(province="Nova Scotia", name="Nova Scotia Jobs", url="https://jobs.novascotia.ca/", notes="Nova Scotia provincial public service postings"),
    JobSource(province="Northwest Territories", name="NWT Careers", url="https://www.gov.nt.ca/careers/en", notes="Northwest Territories government careers"),
    JobSource(province="Nunavut", name="Nunavut Human Resources", url="https://www.gov.nu.ca/human-resources", notes="Nunavut government employment opportunities"),
    JobSource(province="Ontario", name="Ontario Public Service Jobs", url="https://www.gojobs.gov.on.ca/", notes="Ontario public service careers and student programs"),
    JobSource(province="Prince Edward Island", name="PEI Jobs", url="https://www.princeedwardisland.ca/en/topic/jobs", notes="PEI government jobs and hiring"),
    JobSource(province="Quebec", name="Quebec Government Careers", url="https://www.carrieres.gouv.qc.ca/", notes="Quebec public service job portal"),
    JobSource(province="Saskatchewan", name="Saskatchewan Careers", url="https://www.saskatchewan.ca/government/careers", notes="Saskatchewan provincial government jobs"),
    JobSource(province="Yukon", name="Yukon Employment", url="https://yukon.ca/en/employment", notes="Yukon government employment and careers"),

    # Direct youth-facing job links from notes
    JobSource(province="Alberta", name="Alberta 2026 Summer Student Opportunities", url="https://jobpostings.alberta.ca/job/Various-2026-Summer-Student-Opportunities/599010717/", notes="Student positions across Alberta"),
    JobSource(province="British Columbia", name="BC Customer Service Representative", url="https://bcpublicservice.hua.hrsmart.com/hr/ats/Posting/view/122938", notes="Government of British Columbia posting"),
    JobSource(province="Ontario", name="Ontario Court and Client Representative", url="https://www.gojobs.gov.on.ca/Preview.aspx?Language=English&JobID=243492", notes="Ontario Attorney General posting"),
    JobSource(province="Ontario", name="Ontario Parks Summer Student Jobs", url="https://www.gojobs.gov.on.ca/Preview.aspx?Language=English&JobID=239417", notes="Student summer jobs at Ontario Parks"),
    JobSource(province="Ontario", name="Ontario Summer Law Student", url="https://www.gojobs.gov.on.ca/Preview.aspx?Language=English&JobID=243452", notes="Law student posting"),
    JobSource(province="Nunavut", name="Nunavut 2026 Tuglirijavut Student Employment Program", url="https://www.gov.nu.ca/en/jobs/new-2026-tuglirijavut-student-employment-program-iqaluit/604", notes="Nunavut student employment program"),
    JobSource(province="Saskatchewan", name="Saskatchewan Summer Student Program", url="https://www.saskatchewan.ca/Residents/Jobs-Working-and-Training/Find-and-Apply-for-Jobs/Jobs-in-the-Saskatchewan-Public-Service/Jobs-Available-to-Students", notes="Saskatchewan student program resource"),
    JobSource(province="Federal", name="Defence Construction Canada Technical Specialist", url="https://phh.tbe.taleo.net/phh04/ats/careers/v2/viewRequisition?org=DEFENCECONSTRUCTIONCANADA&cws=47&rid=7607", notes="Federal government technical specialist posting"),
]
