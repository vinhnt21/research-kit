# Explanation style

The page uses the same direct declarative prose as `rk-write`, at a slower pace: one new idea at a time, each tied to something the reader already has.

## Rules

1. **State, do not ask.** No question in a heading, paragraph, caption, or exercise. "Why a second test?" becomes "The second test removes false alarms". An exercise is an instruction: "Compute the precision when 5% of people have the condition."
2. **Concrete before abstract.** Show one case, then the general rule, then its name and symbol.
3. **Define before use.** Give a term once, in one sentence, and then keep exactly that term. Do not switch between synonyms.
4. **One step per sentence.** Keep the reason in the same sentence as the step it explains: "because", "so", "which means".
5. **Explain the choice, not only the operation.** Say what the method does, what problem that solves, and what would fail without it, when the paper supports it.
6. **Give numbers a scale.** Write the count behind a percentage, the baseline behind a gain, and the interval behind an estimate.
7. **Keep the paper's strength of claim.** Do not turn "is associated with" into "causes", or one dataset into a general rule.
8. **Cut talk about the page.** Remove "in this section we will see", encouragement, and exclamation marks.

Use an analogy only when each of its parts maps onto a part of the method. Name the point where it stops holding. Never let it replace the definition.

## Rewrites

| Instead of | Write |
| --- | --- |
| How does the model decide? | The model picks the class with the highest score. |
| So what does this mean? | The gain is about one correct answer in fifty. |
| The model significantly outperforms the baseline. | The model scores 0.81 and the baseline 0.74 (95% interval of the difference: 0.03 to 0.11). |
| As mentioned earlier, the loss, or cost, or objective | The loss |
| Imagine the network as a brain. | Each layer receives the scores of the layer before it. |

The numbers in this table are invented to show the form.

## Vietnamese pages

- Viết câu khẳng định, chủ ngữ rõ, một ý mỗi câu. Không dùng câu hỏi tu từ như "Vậy tại sao…?" để dẫn ý.
- Đặt thuật ngữ tiếng Anh trong ngoặc ở lần đầu, sau đó dùng một cách gọi duy nhất.
- Viết thẳng bằng tiếng Việt thay vì dịch từng câu của bài báo. Bớt "việc", "sự", "được thực hiện bởi" khi có động từ thay thế.
- Dùng một kiểu dấu thập phân cho cả trang và khớp với hình.

## Final reading

Read only the headings: they should tell the story of the paper. Read only the figures and captions: they should give the method and the main result. Then compare each number with the record.
