---
permalink: /
title: "Dr Rémi Zallot"
excerpt: "Rémi Zallot is a Senior Lecturer (Associate Professor) in Biochemistry at Manchester Metropolitan University, UK, researching microbial genes and enzymes to advance drug discovery and human health."
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---
**I use comparative genomics and genomic enzymology, backed by experiments at the bench, to assign functions to unknown genes and enzymes; currently, my focus is sterol metabolism in mycobacteria.**

Dalton Building<br>
Chester Street<br>
M1 5GD<br>
Manchester<br>
United Kingdom

Recent News
======
<style>
.recent-news { list-style: none; padding-left: 0; margin: 0 0 0.75em; }
.recent-news li { margin-bottom: 0.4em; line-height: 1.4; }
.recent-news time { color: var(--global-text-color-light); font-size: 0.85em; margin-right: 0.4em; }
</style>
<ul class="recent-news">
{% for post in site.posts limit: 3 %}
  <li>
    <time datetime="{{ post.date | date_to_xmlschema }}">{{ post.date | date: "%b %Y" }}</time>
    <a href="{{ post.url | relative_url }}">{{ post.title | markdownify | remove: "<p>" | remove: "</p>" | strip }}</a>
  </li>
{% endfor %}
</ul>
<p><a href="{{ '/year-archive/' | relative_url }}">All news &rarr;</a></p>

Interests and Expertise
======
A large share of the genes in any bacterial genome have no known function. I try to work out what they do. I start at the computer, comparing genomes and protein families to form a hypothesis, then test it in the lab with microbiology, genetics and biochemistry. Most of my current work is on mycobacteria, where enzymes of unknown function may point to new drug targets.<br />
I also help develop the bioinformatics tools I rely on, in particular the [Enzyme Function Initiative web tools](/portfolio/efi-web-tools/), and I teach other researchers to use them through workshops.<br />
I was lucky with my mentors, and I try to teach the way they taught me.

Initial Training and Previous Work
======
I studied Biology at the <a href="https://www.u-bordeaux.fr">Université de Bordeaux</a>, France, specialising in Biochemistry during my Licence and later exploring Plant Biology and Biotechnology during my Master’s degree. I earned my Doctorate after completing my work at the <a href="https://www.biomemb.cnrs.fr">Laboratoire de Biogenèse Membranaire</a>, where I focused on the “Identification and characterization of a lipase expressed during *Arabidopsis thaliana* reserves hydrolysis.”<br />
In 2011, I moved to the <a href="https://microcell.ufl.edu">Microbiology and Cell Science Department</a> at the <a href="https://www.ufl.edu">University of Florida</a>, USA. There, until 2016, I used comparative genomics to help characterise genes involved in B vitamin metabolism and queuosine tRNA modification in plants and microbes.<br />
In 2016, I joined the <a href="https://efi.igb.illinois.edu">Enzyme Function Initiative</a> team at the <a href="https://www.igb.illinois.edu">Carl R. Woese Institute for Genomic Biology (IGB)</a>, University of Illinois at Urbana-Champaign. Until 2019, I helped develop the EFI web tools, trained biochemists to use them, and worked on characterising genes from the human gut microbiome.<br />
From 2019 to 2022, as a Marie Skłodowska-Curie Fellow at <a href="https://www.swansea.ac.uk/medicine/">Swansea University Medical School</a>, UK, I led the <a href="https://cordis.europa.eu/project/id/839116">deCrYPtion project (ID 839116)</a>, which used large-scale comparative genomics to uncover the functions of *Mycobacterium* cytochrome P450 enzymes. While there, I completed the <a href="https://www.swansea.ac.uk/iss/salt/">Postgraduate Certificate (PGCert) in Teaching in Higher Education</a> at Swansea and became a <a href="https://www.advance-he.ac.uk/fellowship/fellowship">Fellow of the Higher Education Academy (FHEA)</a>.<br />
From 2022 to 2023, I was a Research Associate at the <a href="https://www.mib.manchester.ac.uk/">Manchester Institute of Biotechnology (MIB)</a>, part of <a href="https://www.manchester.ac.uk/">The University of Manchester</a>.<br />

**In June 2023, I joined the Department of Life Sciences at <a href="https://www.mmu.ac.uk/">Manchester Metropolitan University</a> as a Lecturer (Assistant Professor) in Biochemistry, and was promoted to Senior Lecturer (Associate Professor) in August 2024. Following a restructuring of the Faculty of Science and Engineering in August 2026, I am now part of the <a href="https://www.mmu.ac.uk/about-us/faculties/science-engineering/schools/biological-chemical-sciences">School of Biological and Chemical Sciences</a>.**

Current Roles
======
I am the **Module Leader for Biomedical Cell Biology (BCB)**, a final-year optional module for students in the accredited Biomedical Science programme. I also teach on other modules, including Medical Microbiology, and supervise final-year undergraduate projects and Master's students. I also welcome Doctor of Clinical Science (DClinSci) candidates.<br />
I am a **Carbon Literacy Champion** for the <a href="https://www.mmu.ac.uk/about-us/faculties/science-engineering/schools/biological-chemical-sciences">School of Biological and Chemical Sciences</a> and am part of the team that provides <a href="https://www.mmu.ac.uk/sustainability/carbon-literacy">Carbon Literacy training for students</a>.

I am the bacterial lead for the University’s **Genetically Modified Organisms Health and Safety Committee**.

I am an Expert Evaluator for the European Commission Horizon Europe programme, and I am a member of the UKRI Talent Peer Review College (PRC).

I have been a member of the <a href="https://www.microbiologyresearch.org">Microbiology Society</a> since 2019, and I am also a member of the <a href="https://www.ntmnetworkuk.com/">NTM Network UK</a> Basic Science & Microbiology interest group and, since July 2026, of the <a href="https://acidfastclub.com/">Acid Fast Club</a>, the UK's mycobacteria research community.
