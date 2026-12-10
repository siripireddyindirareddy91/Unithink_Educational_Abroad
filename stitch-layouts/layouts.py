"""Page-specific Stitch presentation; never rewrites original content or scripts."""
from pathlib import Path
import json,re,csv,hashlib
ROOT=Path(__file__).resolve().parent.parent
CSS_VERSION=hashlib.sha256((ROOT/'stitch-layouts/layouts.css').read_bytes()).hexdigest()[:12]
DIRECT={
'/':('home','desktop_homepage_full_page'),
'/services/career-clarity':('career','career_clarity_desktop'),
'/study-in-india':('india','study_in_india_desktop'),
'/study-abroad':('abroad','study_abroad_desktop'),
'/study-abroad/plan':('abroad','study_abroad_desktop'),
'/research-paper':('research','research_paper_mentorship_desktop'),
'/services':('pricing','plans_prices_desktop'),
'/tools':('tools','free_tools_landing'),
'/tools/career-assessment':('assessment','tool_career_assessment_intro_questions_results'),
'/career-profile':('profile','tool_career_profile_intro_entry'),
'/tools/college-predictor':('college','tool_college_predictor_india'),
'/tools/admit-chance-predictor':('admit','tool_admit_chance_predictor_abroad'),
'/profile-evaluation':('evaluation','tool_free_profile_evaluation'),
'/tools/study-abroad-cost-calculator':('cost','tool_cost_loan_emi_calculators'),
'/tools/education-loan-emi-calculator':('emi','tool_cost_loan_emi_calculators'),
'/happy-path':('happy','happy_path_quiz_report'),
'/dream-to-degree':('dream','dream_to_degree_career_explorer'),
'/parents':('parents','parents_corner'),
'/guides':('guides','guides_search_listing_detail'),
'/journal':('journal','journal_policy_updates_detail'),
'/counsellors':('team','our_team_leadership_advisory'),
'/stories':('stories','student_stories'),
'/gallery':('gallery','gallery_lightbox'),
'/login':('login','login_selection_desktop'),
'/portal':('student','my_unithink_student_portal_desktop'),
'/partner':('partner','referral_partner_dashboard_desktop'),
}
def mapping(route):
 if route in DIRECT:
  layout,screen=DIRECT[route];return dict(layout=layout,screen=screen,match='direct')
 if route.startswith('/guides/'):layout,screen='reading','guides_search_listing_detail'
 elif route.startswith('/journal/'):layout,screen='news','journal_policy_updates_detail'
 elif 'partner' in route:layout,screen='partner-info','referral_partner_dashboard_desktop'
 elif 'portal' in route or 'documents' in route:layout,screen='documents','my_unithink_student_portal_desktop'
 elif '/universities/' in route:layout,screen='university','study_abroad_desktop'
 elif route.startswith('/study-in-india'):layout,screen='india-detail','study_in_india_desktop'
 elif route.startswith('/study-abroad'):layout,screen='destination','study_abroad_desktop'
 elif route in ['/privacy','/terms','/refund-policy','/disclaimer']:layout,screen='policy','guides_search_listing_detail'
 elif 'assessment' in route:layout,screen='assessment-entry','tool_career_assessment_intro_questions_results'
 elif route.startswith('/services/'):layout,screen='service-detail','career_clarity_desktop'
 else:layout,screen='directory','free_tools_landing'
 return dict(layout=layout,screen=screen,match='derived')
def apply(text,route):
 m=mapping(route)
 text=re.sub(r'<body\b',lambda _: '<body data-stitch-layout="'+m['layout']+'" data-stitch-screen="'+m['screen']+'"',text,count=1)
 # Group original contiguous sections without reordering or serializing any node.
 if m['layout']=='career':
  text=text.replace('<section class="cc-hero"','<div class="stitch-career-top"><section class="cc-hero"',1)
  marker=re.search(r'<section\b[^>]*\bid="book"[^>]*>',text)
  if marker:
   end=text.find('</section>',marker.end())
   text=text[:end+10]+'</div>'+text[end+10:]
 if m['layout']=='evaluation':
  text=re.sub(r'(<div class="wrap narrow"[^>]*>)',r'\1<div class="stitch-evaluation-intro">',text,count=1)
  text=re.sub(r'''(<form\b[^>]*class=["']pe-form["'][^>]*>)''',r'</div>\1',text,count=1)
 return text.replace('</head>','<link rel="stylesheet" href="/stitch-layouts/layouts.css?v='+CSS_VERSION+'"></head>')
def manifest(routes):
 rows=[dict(route=r,**mapping(r)) for r in routes]
 (ROOT/'stitch-layouts/route-screen-map.json').write_text(json.dumps(rows,indent=2)+'\n')
 with (ROOT/'stitch-layouts/route-screen-map.csv').open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=['route','layout','screen','match']);w.writeheader();w.writerows(rows)
 return rows
