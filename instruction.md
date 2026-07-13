There is an Apache-style access log at /app/access.log.



Your task is to parse the log and generate a JSON report at:



&#x20;   /app/report.json



The JSON object must contain exactly these fields:



1\. total\_requests

&#x20;  - Total number of log entries.



2\. unique\_ips

&#x20;  - Number of unique client IP addresses.



3\. top\_path

&#x20;  - The most frequently requested request path.



The output must be valid JSON.

















