import json, sys, re
SKILLS = ['python','javascript','typescript','react','node.js','express','mongodb','sql','postgresql','mysql','java','c++','c#','aws','azure','docker','kubernetes','git','html','css','rest','api','fastapi','flask','machine learning','nlp','data analysis','agile','communication','leadership','testing','ci/cd','graphql','redis','pandas','numpy','django','next.js']
def has(text, skill):
    return bool(re.search(r'(?<![\w])'+re.escape(skill)+r'(?![\w])', text.lower()))
def analyze(resume, job):
    required = [s for s in SKILLS if has(job,s)]
    matched = [s for s in required if has(resume,s)]
    missing = [s for s in required if s not in matched]
    score = round(100*len(matched)/len(required)) if required else 0
    tips = []
    if missing: tips.append('If you have experience with them, add evidence for: '+', '.join(missing[:5])+'.')
    if not re.search(r'\b\d+\s*(%|percent|users|hours|projects|x)', resume.lower()): tips.append('Add measurable outcomes to your experience bullets where possible.')
    if len(resume.split()) < 100: tips.append('Your resume text is short; include more relevant experience and project details.')
    if not required: tips.append('No supported skills were detected in the job description. Add specific technologies or competencies.')
    if not tips: tips.append('Tailor your experience bullets to the role and lead with your strongest outcomes.')
    return {'score':score,'matched':matched,'missing':missing,'tips':tips,'detected':len(required),'wordCount':len(resume.split())}
try:
    data=json.load(sys.stdin); print(json.dumps(analyze(data['resume'],data['job'])))
except Exception as e:
    print(json.dumps({'error':str(e)})); sys.exit(1)
