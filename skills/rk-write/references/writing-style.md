# Writing style: direct declarative prose

Every manuscript, abstract, caption, and reviewer reply from this skill uses one style: **state the point first, in a plain declarative sentence, then give the evidence for it.** The reader learns the finding from the statement, never from a question the author asks and then answers.

The venue's instructions and the authors' stated preference win over this guide. Keep the paper's technical terms exactly as they are.

## Why this style

| Rule it supports | Source |
| --- | --- |
| Known information opens a sentence; the new, important information closes it. Keep the subject next to its verb. | [Gopen and Swan, 1990](https://www.cs.columbia.edu/~djhsu/coms6998-f17/science-of-writing.pdf) |
| One central contribution; context, content, conclusion at the scale of the paper and the section. | [Mensh and Kording, 2017](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005619) |
| Prefer the active voice, because readers follow directly stated results more easily. | [Nature, writing your paper](https://www.nature.com/nature-research/for-authors/write) |
| Avoid direct questions in running text; they make scientific prose sound chatty. | [KTH guide to scientific style](https://www.kth.se/en/larande/sprak/kurser/eng/writing-guide/scientific-style/neutral-to-formal/avoid-direct-questions-ending-with-a-question-mark-1.1151229) |
| Jargon in titles and abstracts goes with fewer citations (correlational, 21,486 cave-research papers). | [Martínez and Mammola, 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8059506) |

The first two sources disagree about the opening of a paragraph: context-content-conclusion starts from context, point-first starts from the claim. This guide uses context first for the paper and the section, and point first for the paragraph.

## The eight rules

1. **State, do not ask.** Write no direct or rhetorical question in prose, headings, captions, or topic sentences. Turn a research question into an objective or a tested hypothesis. A question survives only as quoted material: a survey item, a prompt, a reviewer's words, or a numbered research question the venue requires.
2. **Point first.** The first sentence of a paragraph carries its claim. Evidence, condition, and limit follow in that order.
3. **Actor, then action.** Put the real actor in the subject and the action in the verb: "We trained", "The filter removes". Use the passive when the actor is irrelevant, as in many method steps.
4. **Known, then new.** Start a sentence with something the reader already has. End it with the number, term, or contrast that matters.
5. **One idea per sentence.** Aim for 15 to 25 words. Split a sentence that needs a second "which", a nested parenthesis, or a second result.
6. **Verbs over nouns.** "We compared", not "we performed a comparison of".
7. **One name per concept.** Define a term once and repeat it unchanged. Do not vary it for elegance.
8. **Numbers over adjectives.** Give the value, the comparator, and the uncertainty in place of "significantly better" or "very large". Hedge once, on the claim that needs it.

Cut a sentence that only announces what comes next, praises the work, or repeats the previous sentence.

## Rewrites

| Avoid | Write |
| --- | --- |
| Why does fine-tuning help? We argue that it learns error rates. | Fine-tuning helps mainly because it learns the error rate of each phone. |
| Can a small table replace retraining? | This paper tests whether a small table of error rates can replace retraining. |
| It is worth noting that the proposed method performs an improvement of the F1. | The method raises F1 from 0.58 to 0.62. |
| Experiments were conducted in order to evaluate robustness. | We evaluated robustness on three held-out sites. |
| This shows the importance of labels. | This 0.07 drop shows that the labels, not the sentences, drive the gain. |

The numbers above are invented for illustration. Never copy them into a draft.

## Section openings without questions

- **Introduction, final paragraph:** "This paper measures …", "We test the hypothesis that …", followed by the contributions as statements.
- **Method:** "We split the data by speaker so that no speaker appears in both sets." Action first, reason second.
- **Results:** open with the result and its number, then point to the display: "Model B reached the highest F1 (0.62, 95% CI 0.60 to 0.63; Table 1)."
- **Discussion:** open with the answer to the objective, then the mechanism the evidence supports, then the limit.
- **Heading:** a noun phrase or a claim ("Label quality drives the gain"), not "Why do labels matter?".
- **Reviewer reply:** open with the decision: "We corrected Table 2" or "We kept the split, because …".

## Vietnamese manuscripts

Apply the same eight rules, and write Vietnamese directly rather than translating an English draft.

- Do not open with a self-posed question ("Vậy vì sao …?", "Liệu … có …?", "Câu hỏi đặt ra là …"). Write "Bài báo này kiểm định …", "Kết quả cho thấy …", "Nguyên nhân chính là …".
- Keep the subject and the verb close. Replace "việc thực hiện đánh giá" with "đánh giá", and "một cách hiệu quả" with a number or nothing.
- Drop "được … bởi" when the actor can be the subject: "Nhóm tác giả gán nhãn", not "Nhãn được gán bởi nhóm tác giả".
- Give an established English term once with its Vietnamese gloss, then use one of the two forms throughout.

| Tránh | Viết |
| --- | --- |
| Vậy vì sao mô hình lại sai? Đó là vì dữ liệu lệch. | Mô hình sai chủ yếu vì dữ liệu lệch lớp. |
| Việc tiến hành thực hiện huấn luyện được thực hiện bởi chúng tôi trên hai tập. | Chúng tôi huấn luyện mô hình trên hai tập dữ liệu. |

## Check the draft

Run the prose check from this skill's directory, then read the draft aloud once:

```bash
python3 scripts/check-prose.py draft.md
```

It reads Markdown, LaTeX, HTML, and plain text. A direct question is an error. Long sentences, filler, noun-heavy phrases, question-shaped headings, and a bare "This shows" are warnings to judge. Mark a required quoted question with `prose-ok` in a comment on the same line. The script checks form only; claims still go through [claim-evidence.md](claim-evidence.md).
