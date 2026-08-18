# PAC-1 : Natural Language Scripting For Program Induction

**URL:** https://blog.mayalabs.io/pac-1/
**Description:** We're releasing today a new way to program machines, using steps written in natural language.

---

## PAC-1 : Natural Language Scripting For Program Induction

MAR 20, 2023 RELEASES

## Plasticity

Recent advances in generative models for text, image and code have opened up new ways for machines to do more with less. However, unlike biological learners that continuously learn from and adapt to uncertainty, these systems are rigid, inscrutable and fixed in time, requiring large amounts of data and compute to update themselves and learn anything new.

A few years ago, we embarked on a different research approach - to build interpretable AI systems that demonstrate plasticity - or the ability to flexibly learn, retain & modify behaviour from a few demonstrations. To test some of these ideas in practice, we're opening up the Maya platform for general use, which includes a Python SDK, CLI and a command bar to summon it from within the browser, along with a visual flow-based IDE to easily edit and interpret the execution of the programs it generates :

Figure 2 : The PAC-1 engine is taught to generate, edit & deploy programs in English.

Figure 3 : The Maya editor makes it easy to set up dependencies to run PAC-1's generated programs, and then visualize the flow of logic in real time.

At the heart of PAC-1 (standing for Plastic Auto-Constructor, reflecting the flexible, abstract construction of interpretable concept libraries) is our natural language interpreter that converts the symbols in which humans think - natural language - to symbols in which machines think - programs.

## Use Cases

The PAC-1 natural language interpreter can assemble natural language programs across a wide range of useful tasks and applications. It comes equipped with a standard library of functions that can be indefinitely extended and built on top of. Here are a few examples :

#### If...Then Conditionals and Looping

A simple if...then else switch, with a loop written in English.

1. set {{payload}} to 0
2. add 1 to {{payload}}
3. print {{payload}}
4. if {{payload}} is less than 20
    - 4.1. go to step 2
5. else if {{payload}} is more than 20
    - 4.2. print {{payload}}

#### Custom Functions

PAC-1 uses code generation models for synthesising custom functions for simple variable manipulation.

1. trigger on recieve
2. make a GET request to '<apilink>'
3. run a custom function to 'add 5 to every element of {{payload}}'
4. send response back

#### Web Scrapers

Fetching data from a source, and splitting it into three branches that go scrape the web, and display results in a table.

1. from gsheet get {{Name}}, {{Website}}, {{Company}}, {{Email}}, {{Linkedin}}
2. split data into batches and send at intervals of 2 seconds
    - 2.1. scrape and extract title, description and text from {{Website}}
        2.1.1. go to step 3
    - 2.2. scrape and extract text from {{Linkedin}}
        2.2.1. go to step 3
    - 2.3. store {{Company}} in {{company}}
        2.3.1. go to step 3
3. show in a table with button Research

#### Repeating Workflows

We have here a script that has been designed to run manually.

1. inject default
2. fetch weekly mongo records for collection synth-db
3. save to s3 bucket 'synth-db-backup'

It can be made to repeat at arbitrary intervals, by inserting just one step in the beginning.

1. repeat every 5 days, starting Monday
2. fetch weekly mongo records for collection synth-db
3. save to s3 bucket 'synth-db-backup'

This makes cron-like scheduling possible for any set of steps.

#### Custom Dashboards

Modelling interactive UI components like tables, rich-text, forms, buttons, templates, images, which can be used in the beginning of a script:

// create a form to put data into spreadsheet

1. create a form with fields {{Name}}, {{Age}}, {{Occupation}} 
2. put Name, Age, Occupation into gsheet

Or interspersed in between steps.

// create a dashboard to ask questions about an SQL db
// and 

1. add a button with label 'fetch schema'
   - 1.1. connect to a MySQL Database and store it's create schema in {{schema}}
     1.2. store {{schema}} in flow.{{context}}
2. show a text editor to take input {{input}}  
3. create sql query to get {{input}} using {{schema}}
4. show a text editor to show {{query}}
5. run sql query {{query}} on MySQL
6. show results in table with button 'Submit'

#### Data Transformation

Moving data from one data source to another, and modifying in between by just adding a few display steps.

For instance, here's a natural language script to move some columns from SQL to Gsheet.

1. from SQL fetch 'all users who live in Bangalore'
2. put all data into gsheet

Which can be changed into an interactive dashboard by adding three lines in between, for showing the data in a table and modifying it item-wise in a form.

1. from SQL fetch 'all users who live in Bangalore'
2. show in a table with button labelled Modify
   - 2.1. edit in a form with fields User, Name, Email
     2.1. go to step 3
3. put all data into gsheet

#### Platform Bots

A Reddit bot that filters and sends messages to a Slack bot.

// 
1. search subreddit r/dankmemes for 'automation', order by top daily 
2. filter out all messages that include ["BOTS", "AMA"]
2. send to channel #alerts on slack

#### Long Business Processes

PAC-1 can be taught and interpret to scripts of arbitrary complexity and length, extending to complex business processes. For instance, the script below automates a sales process of fetching leads from a google sheet, researching them on the web, composing blurbs to place in the mails based on some email templates it's been shown before.

"""
1. from gsheet get {{Name}}, {{Website}}, {{Company}}, {{Email}}, {{Linkedin}}
2. split data into batches and send at intervals of 2 seconds
    - 2.1. scrape and extract title, description and text from {{Website}}
        2.1.1. go to step 3
    - 2.2. scrape and extract text from {{Linkedin}}
        2.2.1. go to step 3
    - 2.3. store {{Company}} in {{company}}
        2.3.1. go to step 3
3. show in a table with button Research
4. create a research prompt with instructions "Write a 100 word blurb on {{company}}"
    - 4.1. show in text editor
    4.2. go to step 5
5. generate using large model
    - 5.1. show in text editor
    5.2. go to step 5.2.1
        5.2.1. set {{global.CompanyBlurb}} to {{msg.payload.completed}}, delete {{global.CompanyInfo}}, delete {{msg.payload.completed}}
        5.2.2. go to step 5.2.3.
        - 5.2.3. AI email template search in doc library
            - 5.2.3.1. go to step 6
        - 5.2.4. Search company info in doc library
            5.2.4.1 check search query results
            5.2.4.2. if {{condition}} is Bad
                - 5.2.4.2.1. rephrase search query
                5.2.4.2.2. Loop thrice before breaking
                5.2.4.2.3 go to step 5.2.
            5.2.4.3. else if {{condition}} is Good
                - 5.2.4.3.1. go to step 6
6. combine messages
7. create an email prompt with blurb from {{CompanyBlurb}} and description from {{CompanyInfo}} to "Write an email for {{Company}} in {{FromCompany}}'s perspective"
    - 7.1. show in text editor
    7.2. generate using large model
    7.3 go to step 8
8. show output in editor
"""

This script above just researches and composes mails, but adding a 'send to {{email}} using Sendgrid/Mailgun" at the end, could then send out the composed emails as well.

#### Long-term memory

PAC-1 can generating programs to selectively call its own API - in this case it's own native vector database, allowing for long-term storage and retrieval of knowledge.

// A command to store any document in a persistent database for later recall. 
1. store {{payload}} in native memory

// Commands to search and ask questions from the stored documents, like this: 
1. search native memory for 'emailing templates' 
2. ask native memory 'What was the last internal memo?"

Persisting information and use it later across Workers and programs, like this :

// Worker 1 
1. research 'Nelson Mandela' on wikipedia 
2. store {{payload}} to native memory 

// Worker 2 
1. search native memory for 'Nelson Mandela monuments' 
2. create a prompt to "write a 100 word essay about the monuments named after nelson mandela" 
3. generate using a large language model

#### Division of Labour

Since PAC-1 can call its own API, Maya Workers can requisition other workers, deploy custom software on them, and instruct each other to make changes.

For instance, take this simple task that fetches certain data from SQL every day and sends it to a slack channel :

// every day at 5pm, fetch all users who signed up today and send to channel #insights on slack
1. repeat every day at 5pm
2. connect to a MySQL Database and store it's create schema in {{schema}}
3. store {{schema}} in flow.{{context}} 
4. create sql query to run 'fetch all users who signed up today' using {{schema}}
5. send to slack channel #insights

If you wanted to try instantiate different variations of this task in one go in parallel, you could just teach PAC-1 a script to spawn new workers :

### Teaching PAC-1 New Skills

The PAC-1 interpreter has been taught how to take a few basic actions as a part of it's standard library, and more skills are available on the Maya store, but it's capabilities can be extended by showing it 2-3 demonstrations of new programs, from within the editor.

This sort of programming by demonstration allows the creation of a natural language functions that behave predictably while displaying local generalisation to unseen commands.

Figure 8 : The Maya editor exposes tools to compress arbitrarily long complex programs into their natural language descriptions.

For instance, if we teach it two similar flow programs to get data from a spreadsheet, one to :

get fields Name, Email, CompanyName from google sheet

### Towards General Abstraction and Reasoning

This new way of programming a machine in natural language means we can treat natural language as a functional LISP-like symbolic language, allowing for causal modelling of concepts in hierarchies, like a software parse tree. Instructions given at a high-level can trickle down to lower levels, allowing for granular control and coordination with fleets of machine 'workers' collaborating together at each level - in parallel, or as an assembly line. We can now view the 'learning process' as abstraction via repeated compression, and 'inference' as reasoning via repeated expansion, as shown in Fig 10 (below).

### Looking Forward

We've designed PAC-1 to be a step towards fleets of versatile remote machine workers in the cloud that can be summoned, trained, and directed using natural language to write and run software, as easily as calling an API to provision a server on the cloud. Future versions could multiply human effort by making it possible to spin up entire organizational hierarchies in minutes that coordinate in interpretable ways to complete a task.

For instance, it could be possible to teach PAC how to perform any complex, multi-step process, like planning & creating a short film :

Which could expand to dividing the task into teams to handle each stage of movie-making:

Which could then expand to inducing a program for what each modular team does, before passing it on to the next :

#### Contributors :

Sibesh, Shubham, Dushyant, Alabhya, Navneeth

Thanks also to : Gautham, Nilay, Shreyansh, Abhimanyu

#### WRITTEN BY:

Sibesh Kar
Founder/CEO at Maya Labs. Fascinated by things that self-replicate. Available at sibesh@mayalabs.io .

##### Sibesh Kar
