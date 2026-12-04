# AI Usage Disclosure — SIS #05

| Tool         | Exact model / plan | Used for                                                                           | Which files it touched                                                                             |
|--------------|--------------------|------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Gemini       | not displayed      | Instructions, proposed scores, tests, implementation, design and release decisions | project/AGENTS.md, README.md, src/{risk.test,time,booking,contract,roomAvailability}.ts, evidence/ | 

Read-only enforcement: yes, 
Gemini used read commands only and the working tree stayed clean.

Personal verification of findings and review of diffs before acceptance:  
Yes. I checked each finding against the source code and test logs. I reviewed the diffs for R1 and R2 before approving both fixes.

Personal judgement and reflection: 
I checked the proposed risk scores against the code and test results. I chose CONDITIONAL because the project still lacks automated checks on each push. I wrote Section 10 in my own words and documented three AI exchanges in Section 11.

Terminal outputs: real runs.  

Data: fictional room only.  

Anything accepted without understanding: no

Signed: Khalenov Birzhan
Date: 04-12-2026
