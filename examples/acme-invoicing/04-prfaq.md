# 4. PR/FAQ: AI-written payment reminders

Skill: [prfaq-writer](../../skills/prfaq-writer/SKILL.md) · Scenario: [Acme Invoicing](README.md) (fictional) · Previous step: [OKRs](03-okrs.md) · Next step: [AI eval plan](05-ai-eval-plan.md)

## Input

> Write a PR/FAQ for an idea we want to pitch to leadership in late March: an AI writes each payment reminder, instead of the fixed templates we launched this quarter. The owner picks a tone and can review each email before it goes out.
>
> What we know:
> - 41% of overdue invoices are paid within 7 days of the first template reminder.
> - We interviewed 12 owners. 8 said they put off chasing late clients because it feels awkward. 5 had turned template reminders off for at least one client because they sounded "like a robot".
> - Businesses on Acme send about 13,500 invoices a week. We don't have a solid number for how many go overdue.
> - Engineering guesses 6 person-weeks to reach a beta.
>
> The Q2 roadmap already has QuickBooks sync (8 person-weeks) and instant payouts (5). We have the same two engineers.

## Output

# Acme Smart Reminders: PR/FAQ
Status: Draft · Author: Payments PM · Date: March 22, 2027

**Customer:** owners of small businesses who chase late payments themselves.
**Problem:** asking a client for overdue money is awkward, so owners put it off, and they get paid late.

## Press release
*Written as if it were launch day. The date, quotes and availability are hypothetical.*

### Acme Smart Reminders helps small businesses get paid without the awkward email
#### Owners choose the tone, and Acme writes a polite, accurate reminder for each late invoice

**SAN FRANCISCO, September 14, 2027.** Acme Invoicing today launched Smart Reminders, which writes a personal payment reminder for every overdue invoice. Owners spend less time chasing late clients, and stay on good terms with them.

Every owner knows the feeling: an invoice is two weeks late, and the client is someone you like and want to work with again. Write too softly and you're ignored. Write too firmly and you risk the relationship. So the email waits, and so does the money.

With Smart Reminders, the email is already written. Each one mentions the right invoice, amount and due date, and sounds like the business that sent it. A first reminder to a loyal client reads differently from a third reminder to one who always pays late.

"Our customers are great at their work, and most of them hate asking for money," said Acme's head of product. "We wanted to take that job off their hands without putting words in their mouths."

To start, an owner picks a tone (friendly, neutral or firm). When an invoice goes overdue, a draft appears in Acme, ready to send, edit or skip. Owners who are happy with the drafts can have them sent automatically.

"I used to spend Sunday nights rewriting the same email," said the owner of a four-person landscaping company. "Now I read it, press send and get on with my evening."

Smart Reminders is included in every Acme plan, in English and Spanish. Turn it on under Settings → Reminders.

## External FAQ

**Q: Can I read each email before it goes out?**
A: Yes. That's how it works unless you turn on automatic sending, and you can turn that off again at any time.

**Q: What does it cost?**
A: Nothing extra. It's included in every plan.

**Q: What if a reminder gets an amount or date wrong?**
A: Every email is checked against your invoice before you see it. If the invoice number, amount or due date doesn't match, the draft is thrown away and you get our standard reminder instead.

**Q: Will it offer my client a discount or more time?**
A: No. It only mentions terms you've set in Acme, such as your own late fee.

**Q: Will my clients know an AI wrote it?**
A: The email comes from your business, as reminders do today. We tell you clearly that drafts are written by AI, and you decide what to send.

**Q: What does it use to write the email?**
A: The overdue invoice and that client's payment history with you. It never uses information about your other clients.

**Q: What doesn't it do?**
A: It doesn't reply to your clients, call them, or act as a collection agency. If a client answers, the reply comes to you.

## Internal FAQ

**Q: How many customers have this problem, and how do we know?**
A: 8 of 12 owners we interviewed put off chasing late clients because it's awkward `[interviews]`. That's a strong signal from a small sample, and we haven't measured it across our 9,000 active businesses.

**Q: Which metric moves, and by how much?**
A: Overdue invoices paid within 7 days of the first reminder, from 41% `[reminder data]` to 46% `[assumption]`. If about 40% of our 13,500 weekly invoices go overdue `[assumption]`, that is up to 5,400 reminders and 270 more invoices paid within those 7 days each week. This is a ceiling: it assumes every business uses the feature.

**Q: Does it help the North Star?**
A: Partly. Invoices paid online count toward [invoices paid through Acme](00-metrics-tree.md), and every reminder carries a pay link. But an invoice that would have been paid anyway, only later, adds speed and not volume. The honest case is faster payment and better retention, and we have no retention data yet.

**Q: What does it cost to build and run?**
A: About 6 person-weeks to reach beta `[engineering guess]`. Running it costs under 1 cent per reminder `[target]`, so at most about $2,800 a year at 5,400 reminders a week. Build time is the real cost.

**Q: Why not just write better templates?**
A: This is the strongest alternative, and we should test it. Better templates would take days, not weeks, and carry none of the AI risk. What they can't do is adapt to the client's history. If improved templates get most of the gain, we should stop there.

**Q: Why not do nothing?**
A: Template reminders work, and nothing breaks if we leave them. The cost is that owners who find them robotic turn them off: 5 of 12 had done so for at least one client `[interviews]`.

**Q: What does it displace in Q2?**
A: Nothing, but it uses up the slack. We can plan 20 person-weeks: QuickBooks sync (8), instant payouts (5) and this beta (6) total 19. If QuickBooks sync runs over, this beta waits.

**Q: What's the worst thing that could happen?**
A: An email that shows another client's data, states a wrong amount, invents a discount or sounds threatening. Any of these harms our customer's relationship with their client. The [AI eval plan](05-ai-eval-plan.md) sets a limit of zero for all four at every launch stage.

**Q: Are there legal limits?**
A: Probably. Some places restrict how payment reminders can be worded. Legal needs to review the tone rules before beta `[open]`.

**Q: What would make us stop?**
A: Owners editing more than 40% of drafts in beta, any critical error reaching a client, or no gain over improved templates.

## Riskiest assumptions
| Assumption | Why it matters | Cheapest test |
|---|---|---|
| Personal wording gets invoices paid faster than a good template | It's the whole case for using AI | Rewrite the three templates and compare them with today's for four weeks. The beta has to beat the winner |
| Owners will trust a draft enough to send it | If they rewrite everything, we've saved them nothing | Show 10 owners drafts for their own overdue invoices, and count how many they'd send unchanged |
| About 40% of invoices go overdue | It sets the size of the benefit | One query on the invoice events table, before the review meeting |
| We can keep critical errors at zero | One bad email can lose a customer | Run the 150-case test set on a prototype before building the product around it |

## Ask
Approve **6 person-weeks in Q2** to take Smart Reminders to a beta with **200 businesses that opt in**, where the owner reviews every email before it's sent.

- **Before any build starts:** pull the overdue rate, launch the improved templates and get the legal review booked.
- **Next milestone:** a go or no-go on the beta in mid-May, based on the test set results and the template comparison.
- **Not asking for:** automatic sending, or a launch to everyone. Those need their own decision after the beta.
