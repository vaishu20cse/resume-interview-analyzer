# Readywork — Resume & Mock Interview Analyzer

A full-stack career preparation application using React, Node.js/Express, Python and MongoDB, with optional OpenAI-powered interview coaching.

## Features
- Extract text from a PDF resume or paste text; compare it to a job description using a transparent Python keyword matcher.
- Create an account and save resume versions, job descriptions and match results in MongoDB. Browse, reopen and delete your saved analyses.
- Generate a role-specific question and get AI feedback on an answer using the OpenAI API. Signed-in users can review or delete feedback history. A fixed question set and basic rule-based feedback are available without AI.
- Use the analyzer without an account; guest results are not saved.

## Local setup

Prerequisites: Node.js 20+, npm, Python 3 and MongoDB. Copy `.env.example` to `.env` and edit it:

```
MONGODB_URI=mongodb://127.0.0.1:27017/readywork
JWT_SECRET=<a random secret of at least 32 characters>
OPENAI_API_KEY=<your OpenAI API key>
OPENAI_MODEL=gpt-4o-mini
```

Generate a random secret with `node -e "console.log(require('crypto').randomBytes(32).toString('hex'))"`. Keep `.env` private. OpenAI requires a valid account, API key, model access and billing; usage may incur charges. Without MongoDB, guest analysis still works but accounts/history do not. Without an OpenAI key, AI features return a configuration error, while basic practice still works.

```
npm ci
npm run dev
```

Open the Vite URL printed in the terminal (usually http://localhost:5173). The backend runs on port 3001. For a production-style local run: `npm run build`, then `npm start`, and open http://localhost:3001.

## Docker deployment

Install Docker and Docker Compose. Copy `.env.example` to `.env`, set a strong `JWT_SECRET` and your OpenAI API key, then run:

```
docker compose up --build -d
```

Visit http://localhost:3001. Data persists in the `mongo_data` Docker volume. `docker compose down` stops services; adding `-v` **deletes the database**. Compose keeps MongoDB on its private network, but it is not a hardened production database: for public deployments use a managed MongoDB instance with authentication, TLS, backups and access controls. Put the app behind HTTPS, configure a domain and secure reverse proxy, and set `TRUST_PROXY=1` only when that proxy is trusted. Set `NODE_ENV=production`, `MONGODB_URI`, `JWT_SECRET`, `OPENAI_API_KEY`, `OPENAI_MODEL`, and `PORT` in your hosting environment. For horizontal scaling, replace the in-memory rate limiter with a shared store. Review hosting, privacy, retention, account recovery and operational requirements before launch.

## Privacy and limitations

- Resume and job text is sent to your server for parsing and analysis. Signed-in analyses store both texts in MongoDB. Interview generation sends the role and the first 10,000 characters of the job description to OpenAI; feedback sends the role, question and answer to OpenAI. Do not submit sensitive information without understanding the provider's data policies. Saved entries can be deleted from History.
- Tokens are kept in browser localStorage; mitigate XSS and consider short-lived, secure HttpOnly cookies for a hardened production system. HTTPS is essential. No email verification, password reset, or account deletion is implemented.
- Resume scoring is **not AI or an ATS prediction**: it is the percentage of supported job-description skills found as exact keywords in the resume. It can miss synonyms and context; no score is given if no supported skills are detected. The Python skill list can be extended in `server/analyzer.py`.
- AI output may be inaccurate and should not be treated as a hiring decision or as verified technical assessment. It is generated after submission, not while typing.
- Scanned/image-only PDFs need OCR, which is not included; PDFs are capped at 5 MB.
- No performance improvement has been measured. Do not claim the suggested 40% reduction without a reproducible benchmark.
