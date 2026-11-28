# Professor Review Analyzer

What happens when a student praises the examples but calls the deadlines confusing? This Python command-line tool reads reviews from a CSV and shows which ones its scoring rules label Good, Medium, or Bad. It prints totals for the dataset, each professor, and each gender label supplied in the file.

## How the scoring works

The program splits each review into clauses and words. Each recognized positive word adds one point and each negative word subtracts one. A nearby negation reverses that word's score. Positive totals become Good, negative totals become Bad, and zero becomes Medium. For example, “Helpful notes but confusing deadlines” earns +1 for *helpful* and −1 for *confusing*, so it lands in Medium. A factual comment with no matches also lands there.

## Sample results

```mermaid
pie showData
    title Classifications across 16 fictional reviews
    "Good" : 7
    "Medium" : 5
    "Bad" : 4
```

*Figure 1. Seven of the sixteen sample comments earned a positive score. Five had either balanced language or no recognized sentiment words.*

The sample includes four fictional professors with four reviews each. Run the detailed view to trace any count back to the sentence that produced it. Names, reviews, and labels were invented for the demo. No Rate My Professors records were used.

## Run the demo

Download [the script](./analyze_reviews.py) and [the sample CSV](./sample_reviews.csv) into the same folder. From that folder, run the following with Python 3.8 or newer. No extra packages are required.

```sh
python analyze_reviews.py --show-reviews
```

To summarize another UTF-8 CSV, run `python analyze_reviews.py your_reviews.csv`. Use the headers `professor,gender,review`. Quote review text containing commas. A blank gender is displayed as Unspecified.

## Implementation and limits

The program reads one CSV row at a time. Nested loops inspect the words in each clause, then update dictionary-based counters for each group. Good % is the number of Good reviews in that group divided by its total. The classifier can miss sarcasm and unfamiliar vocabulary. The gender table describes the supplied rows only, and the program never guesses a label from a name.
