import datetime

# RSS Feed Sources
RSS_FEEDS = {
    "tech": [
        "https://hnrss.org/frontpage?count=20",
        "https://feeds.feedburner.com/TechCrunch/",
        "https://www.theverge.com/rss/index.xml",
        "https://feeds.arstechnica.com/arstechnica/index",
        "https://www.wired.com/feed/rss",
    ],
    "world": [
        "https://feeds.bbci.co.uk/news/world/rss.xml",
        "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
        "https://www.theguardian.com/world/rss",
        "https://feeds.reuters.com/reuters/worldnews",
    ],
    "economics": [
        "https://feeds.bbci.co.uk/news/business/rss.xml",
        "https://rss.nytimes.com/services/xml/rss/nyt/Economy.xml",
        "https://www.economist.com/feeds/print-sections/77/business.xml",
        "https://feeds.reuters.com/reuters/businessNews",
    ],
    "finance_india": [
        "https://economictimes.indiatimes.com/markets/rssfeeds/1977021501.cms",
        "https://www.moneycontrol.com/rss/market.xml",
        "https://www.business-standard.com/rss/markets-101.rss",
        "https://www.livemint.com/market/feed.xml",
    ],
}

# Country-specific news feeds (users can select their country)
COUNTRY_FEEDS = {
    "Global (English)": [
        "https://feeds.bbci.co.uk/news/world/rss.xml",
        "https://rss.nytimes.com/services/xml/rss/nyt/World.xml",
        "https://www.theguardian.com/world/rss",
        "https://feeds.reuters.com/reuters/worldnews",
    ],
    "India": [
        "https://timesofindia.indiatimes.com/rssfeeds/296589292.cms",
        "https://www.thehindu.com/news/national/feeder/default.rss",
        "https://indianexpress.com/feed/",
        "https://www.ndtv.com/rss/india",
    ],
    "USA": [
        "https://rss.nytimes.com/services/xml/rss/nyt/US.xml",
        "https://feeds.bbci.co.uk/news/world/us_and_canada/rss.xml",
        "https://www.washingtonpost.com/arcio/rss/",
        "https://feeds.npr.org/1001/rss.xml",
    ],
    "United Kingdom": [
        "https://feeds.bbci.co.uk/news/uk/rss.xml",
        "https://www.theguardian.com/uk/rss",
        "https://www.telegraph.co.uk/rss.xml",
        "https://www.independent.co.uk/rss",
    ],
    "Canada": [
        "https://www.cbc.ca/cmlink/rss-world",
        "https://feeds.bbci.co.uk/news/world/us_and_canada/rss.xml",
        "https://globalnews.ca/feed/",
    ],
    "Australia": [
        "https://www.abc.net.au/news/feed/51120/rss.xml",
        "https://www.smh.com.au/rss/feed.xml",
        "https://www.theguardian.com/australia-news/rss",
    ],
    "Germany": [
        "https://rss.dw.com/atom/rss-en-world",
        "https://www.spiegel.de/international/index.rss",
        "https://www.dw.com/en/top-stories/s-9097/rss",
    ],
    "France": [
        "https://www.lemonde.fr/en/rss/une.xml",
        "https://www.france24.com/en/rss",
        "https://www.rfi.fr/en/rss",
    ],
    "Japan": [
        "https://www3.nhk.or.jp/nhkworld/en/rss/world.xml",
        "https://feeds.japantimes.co.jp/en/news",
        "https://www.asahi.com/ajw/feed/",
    ],
    "China": [
        "https://www.chinadaily.com.cn/rss/world_rss.xml",
        "https://www.globaltimes.cn/rss.xml",
        "https://www.shanghaidaily.com/rss.xml",
    ],
    "Singapore": [
        "https://www.channelnewsasia.com/rssfeeds/8395986",
        "https://www.straitstimes.com/news/singapore/rss.xml",
        "https://www.businesstimes.com.sg/rss",
    ],
    "UAE / Middle East": [
        "https://www.khaleejtimes.com/arcio/rss/",
        "https://gulfnews.com/rss/",
        "https://english.alarabiya.net/arcio/rss/",
    ],
    "Brazil": [
        "https://www1.folha.uol.com.br/internacional/en/rss.xml",
        "https://riotimesonline.com/feed/",
    ],
    "South Africa": [
        "https://www.news24.com/news24/rss",
        "https://www.timeslive.co.za/feed/",
        "https://mg.co.za/feed/",
    ],
    "Pakistan": [
        "https://www.dawn.com/feeds/latest",
        "https://tribune.com.pk/feed/",
        "https://www.dawn.com/feeds/world",
    ],
    "Bangladesh": [
        "https://www.thedailystar.net/rss.xml",
        "https://bdnews24.com/rss/en",
    ],
    "Sri Lanka": [
        "https://www.dailymirror.lk/rss.xml",
        "https://www.adaderana.lk/rss/",
        "https://www.newsfirst.lk/feed/",
    ],
    "Nepal": [
        "https://kathmandupost.com/rss/",
        "https://thehimalayantimes.com/feed/",
        "https://www.nepalitimes.com/feed/",
    ],
}

# Law Sources
LAW_SOURCES = {
    "india_code": "https://www.indiacode.nic.in/handle/123456789/",
    "prs_india": "https://prsindia.org/billtrack",
}

# Comprehensive list of Indian laws with descriptions
ALL_INDIAN_LAWS = [
    {"title": "Constitution of India, 1950", "category": "constitutional", "year": "1950", "description": "The supreme law of India, laying down the framework defining fundamental political principles, structure, procedures, powers, and duties of government institutions."},
    {"title": "Indian Penal Code (IPC), 1860", "category": "criminal", "year": "1860", "description": "The official criminal code of India covering all substantive aspects of criminal law."},
    {"title": "Code of Criminal Procedure (CrPC), 1973", "category": "criminal", "year": "1973", "description": "The main legislation on procedure for administration of substantive criminal law in India."},
    {"title": "Indian Evidence Act, 1872", "category": "criminal", "year": "1872", "description": "Contains the rules and guidelines governing the admissibility of evidence in Indian courts."},
    {"title": "Code of Civil Procedure (CPC), 1908", "category": "civil", "year": "1908", "description": "The procedural law relating to administration of civil proceedings in India."},
    {"title": "Companies Act, 2013", "category": "corporate", "year": "2013", "description": "The primary legislation governing incorporation, regulation, and dissolution of companies in India."},
    {"title": "Income Tax Act, 1961", "category": "taxation", "year": "1961", "description": "The charging statute of Income Tax in India, providing for levy, administration, collection, and recovery of income tax."},
    {"title": "Goods and Services Tax (GST) Act, 2017", "category": "taxation", "year": "2017", "description": "Comprehensive indirect tax levy on manufacture, sale, and consumption of goods and services nationwide."},
    {"title": "Customs Act, 1962", "category": "taxation", "year": "1962", "description": "Governs the import and export of goods, levy of customs duties, and related procedures."},
    {"title": "GST Compensation to States Act, 2017", "category": "taxation", "year": "2017", "description": "Provides for compensation to states for loss of revenue arising from implementation of GST."},
    {"title": "Securities and Exchange Board of India (SEBI) Act, 1992", "category": "corporate", "year": "1992", "description": "Established SEBI to protect investors and regulate securities markets."},
    {"title": "Insolvency and Bankruptcy Code (IBC), 2016", "category": "corporate", "year": "2016", "description": "Consolidates and amends laws relating to reorganization and insolvency resolution of corporate persons."},
    {"title": "Negotiable Instruments Act, 1881", "category": "corporate", "year": "1881", "description": "Governs the use of negotiable instruments like promissory notes, bills of exchange, and cheques."},
    {"title": "The Competition Act, 2002", "category": "corporate", "year": "2002", "description": "Prevents practices having adverse effect on competition, promotes and sustains competition in markets."},
    {"title": "Transfer of Property Act, 1882", "category": "property", "year": "1882", "description": "Governs the transfer of property during the lifetime of the parties involved."},
    {"title": "Indian Contract Act, 1872", "category": "civil", "year": "1872", "description": "The principal law governing contracts in India, covering general principles and specific contracts."},
    {"title": "Specific Relief Act, 1963", "category": "civil", "year": "1963", "description": "Defines the remedies available to enforce civil rights through specific performance and injunctions."},
    {"title": "The Limitation Act, 1963", "category": "civil", "year": "1963", "description": "Prescribes the time limits within which various legal proceedings must be initiated."},
    {"title": "Hindu Marriage Act, 1955", "category": "family", "year": "1955", "description": "Governs marriage, divorce, and related matters among Hindus."},
    {"title": "Hindu Succession Act, 1956", "category": "family", "year": "1956", "description": "Governs inheritance and succession among Hindus, including rights of daughters."},
    {"title": "Muslim Personal Law (Shariat) Application Act, 1937", "category": "family", "year": "1937", "description": "Governs personal matters of Muslims including marriage, divorce, inheritance."},
    {"title": "Indian Divorce Act, 1869", "category": "family", "year": "1869", "description": "Governs divorce and related matters for Christians in India."},
    {"title": "Special Marriage Act, 1954", "category": "family", "year": "1954", "description": "Provides for marriage between persons of different religions or castes."},
    {"title": "Guardians and Wards Act, 1890", "category": "family", "year": "1890", "description": "Governs the appointment and regulation of guardians for minors."},
    {"title": "The Factories Act, 1948", "category": "labour", "year": "1948", "description": "Ensures health, safety, welfare, and working conditions of factory workers."},
    {"title": "Industrial Disputes Act, 1947", "category": "labour", "year": "1947", "description": "Governs resolution of industrial disputes, layoffs, retrenchment, and strikes."},
    {"title": "Minimum Wages Act, 1948", "category": "labour", "year": "1948", "description": "Fixes minimum wages for certain employments to prevent exploitation of labour."},
    {"title": "Employees' Provident Funds Act, 1952", "category": "labour", "year": "1952", "description": "Establishes provident fund, pension, and deposit-linked insurance for employees."},
    {"title": "Payment of Gratuity Act, 1972", "category": "labour", "year": "1972", "description": "Provides for payment of gratuity to employees on termination of employment."},
    {"title": "Maternity Benefit Act, 1961", "category": "labour", "year": "1961", "description": "Regulates employment of women before and after childbirth and provides maternity benefits."},
    {"title": "Workmen's Compensation Act, 1923", "category": "labour", "year": "1923", "description": "Provides compensation to workers injured or disabled during employment."},
    {"title": "The Environment Protection Act, 1986", "category": "environment", "year": "1986", "description": "Umbrella legislation for protection and improvement of environment and prevention of hazards."},
    {"title": "Forest Conservation Act, 1980", "category": "environment", "year": "1980", "description": "Provides for conservation of forests and regulation of diversion of forest land."},
    {"title": "Wildlife Protection Act, 1972", "category": "environment", "year": "1972", "description": "Protects wild animals, birds, and plants and regulates hunting and trade."},
    {"title": "Water (Prevention and Control of Pollution) Act, 1974", "category": "environment", "year": "1974", "description": "Prevents and controls water pollution and maintains water quality."},
    {"title": "Air (Prevention and Control of Pollution) Act, 1981", "category": "environment", "year": "1981", "description": "Prevents, controls, and reduces air pollution."},
    {"title": "Consumer Protection Act, 2019", "category": "consumer", "year": "2019", "description": "Protects consumer rights and establishes authorities for timely and effective administration."},
    {"title": "Bureau of Indian Standards Act, 2016", "category": "consumer", "year": "2016", "description": "Establishes BIS for standardization, marking, and quality certification of goods."},
    {"title": "Copyright Act, 1957", "category": "intellectual_property", "year": "1957", "description": "Protects original literary, dramatic, musical, and artistic works from unauthorized use."},
    {"title": "Patents Act, 1970", "category": "intellectual_property", "year": "1970", "description": "Governs patent protection for inventions in India."},
    {"title": "Trade Marks Act, 1999", "category": "intellectual_property", "year": "1999", "description": "Provides for registration and protection of trademarks and prevention of fraudulent marking."},
    {"title": "Designs Act, 2000", "category": "intellectual_property", "year": "2000", "description": "Protects the designs of industrial products and articles."},
    {"title": "Geographical Indications of Goods Act, 1999", "category": "intellectual_property", "year": "1999", "description": "Provides registration and protection of geographical indications of goods."},
    {"title": "The Banking Regulation Act, 1949", "category": "banking", "year": "1949", "description": "Regulates the functioning of banks in India, including licensing, management, and operations."},
    {"title": "Reserve Bank of India Act, 1934", "category": "banking", "year": "1934", "description": "Established the RBI and governs its functions including monetary policy and currency issuance."},
    {"title": "Insurance Act, 1938", "category": "banking", "year": "1938", "description": "Governs the insurance business in India including regulation of insurers."},
    {"title": "Insurance Regulatory and Development Authority (IRDA) Act, 1999", "category": "banking", "year": "1999", "description": "Established IRDA to regulate and promote the insurance industry."},
    {"title": "Payment and Settlement Systems Act, 2007", "category": "banking", "year": "2007", "description": "Regulates payment and settlement systems in India."},
    {"title": "Right to Education (RTE) Act, 2009", "category": "education", "year": "2009", "description": "Provides free and compulsory education to all children aged 6-14 years."},
    {"title": "University Grants Commission (UGC) Act, 1956", "category": "education", "year": "1956", "description": "Established UGC for coordination and maintenance of standards in higher education."},
    {"title": "AICTE Act, 1987", "category": "education", "year": "1987", "description": "Established AICTE for planning and regulation of technical education."},
    {"title": "Indian Medical Council Act, 1956", "category": "health", "year": "1956", "description": "Established the Medical Council of India for regulation of medical education and practice."},
    {"title": "Drugs and Cosmetics Act, 1940", "category": "health", "year": "1940", "description": "Regulates import, manufacture, distribution, and sale of drugs and cosmetics."},
    {"title": "Clinical Establishments Act, 2010", "category": "health", "year": "2010", "description": "Provides registration and regulation of clinical establishments."},
    {"title": "Information Technology Act, 2000", "category": "cyber", "year": "2000", "description": "Provides legal recognition for electronic transactions and addresses cyber crimes."},
    {"title": "IT (Intermediary Guidelines and Digital Media Ethics Code) Rules, 2021", "category": "cyber", "year": "2021", "description": "Regulates social media intermediaries and digital media content publishers."},
    {"title": "Personal Data Protection Bill", "category": "cyber", "year": "2023", "description": "Governs protection of personal data and establishes Data Protection Authority."},
    {"title": "The Aadhaar (Targeted Delivery of Financial and Other Subsidies) Act, 2016", "category": "cyber", "year": "2016", "description": "Provides legal framework for Aadhaar, enabling targeted delivery of subsidies."},
    {"title": "Right to Information (RTI) Act, 2005", "category": "constitutional", "year": "2005", "description": "Empowers citizens to access information under the control of public authorities."},
    {"title": "Prevention of Corruption Act, 1988", "category": "criminal", "year": "1988", "description": "Prevents corruption in government departments and public sector undertakings."},
    {"title": "The Protection of Children from Sexual Offences (POCSO) Act, 2012", "category": "criminal", "year": "2012", "description": "Protects children from sexual assault, harassment, and pornography."},
    {"title": "The Dowry Prohibition Act, 1961", "category": "criminal", "year": "1961", "description": "Prohibits giving, taking, or demanding dowry, directly or indirectly."},
    {"title": "Narcotic Drugs and Psychotropic Substances (NDPS) Act, 1985", "category": "criminal", "year": "1985", "description": "Prohibits and regulates narcotic drugs and psychotropic substances."},
    {"title": "Arms Act, 1959", "category": "criminal", "year": "1959", "description": "Regulates possession, acquisition, and sale of arms and ammunition."},
    {"title": "Motor Vehicles Act, 1988", "category": "civil", "year": "1988", "description": "Governs road transport vehicles, traffic regulation, and road safety."},
    {"title": "Electricity Act, 2003", "category": "civil", "year": "2003", "description": "Consolidates laws relating to generation, transmission, distribution, and use of electricity."},
    {"title": "Land Acquisition, Rehabilitation and Resettlement Act, 2013", "category": "property", "year": "2013", "description": "Governs land acquisition for industrial and infrastructure projects with fair compensation."},
    {"title": "Real Estate (Regulation and Development) Act, 2016 (RERA)", "category": "property", "year": "2016", "description": "Establishes RERA for regulation and development of the real estate sector."},
    {"title": "The Benami Transactions (Prohibition) Act, 1988", "category": "property", "year": "1988", "description": "Prohibits benami transactions and the right to recover property held benami."},
    {"title": "Indian Partnership Act, 1932", "category": "corporate", "year": "1932", "description": "Governs partnership firms and their operation in India."},
    {"title": "Limited Liability Partnership (LLP) Act, 2008", "category": "corporate", "year": "2008", "description": "Provides for the formation and regulation of Limited Liability Partnerships."},
    {"title": "Foreign Exchange Management Act (FEMA), 1999", "category": "corporate", "year": "1999", "description": "Consolidates and amends laws relating to foreign exchange to facilitate external trade."},
    {"title": "Prevention of Money Laundering Act (PMLA), 2002", "category": "criminal", "year": "2002", "description": "Prevents money laundering and provides for confiscation of proceeds of crime."},
]

# Law Categories in India
LAW_CATEGORIES = {
    "constitutional": "Constitutional Laws",
    "criminal": "Criminal Laws",
    "civil": "Civil Laws",
    "corporate": "Corporate & Business Laws",
    "taxation": "Taxation Laws",
    "labour": "Labour & Employment Laws",
    "property": "Property & Real Estate Laws",
    "family": "Family & Personal Laws",
    "environment": "Environmental Laws",
    "consumer": "Consumer Protection Laws",
    "intellectual_property": "Intellectual Property Laws",
    "banking": "Banking & Finance Laws",
    "education": "Education Laws",
    "health": "Health & Medical Laws",
    "cyber": "Cyber & IT Laws",
}

# Polling intervals in seconds
POLL_INTERVALS = {
    "news": 45,       # 45 seconds for news feeds
    "laws": 120,      # 2 minutes for law data
}

# Current year for law filtering
CURRENT_YEAR = str(datetime.datetime.now().year)

# App info
APP_INFO = {
    "name": "World Tech Updates",
    "version": "2.0",
    "company": "LRD-TECH",
    "founder": "LRD-SOUL / R.KARTIK",
    "social_telegram": "lrd_soul",
    "social_instagram": "lrd_soul",
    "description": "A real-time news, finance, and legal updates aggregator covering technology, world events, economics, Indian markets, and comprehensive Indian laws.",
}