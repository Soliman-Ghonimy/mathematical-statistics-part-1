# Mathematical Statistics, Part I: Fundamentals of Probability and Distributions — computer labs

Companion code for the Arabic edition of **Mathematical Statistics, Part I: Fundamentals of Probability and Distributions**
(«أساسيات الاحتمالات والتوزيعات للهندسة وعلوم البيانات: النظرية والتطبيق») by Prof. Abdulhadi N. Ahmed and Eng. Soliman Ghonimy.

Every chapter of the book has short computer labs, each written twice, in **Python** and in **R**,
with the output printed beside the code. This repository holds that exact code and its real outputs.
The QR code printed next to each lab opens its page:
`https://soliman-ghonimy.github.io/mathematical-statistics-part-1/<lab id>` (for example [https://soliman-ghonimy.github.io/mathematical-statistics-part-1/lab11-10](https://soliman-ghonimy.github.io/mathematical-statistics-part-1/lab11-10)).

## Contents

| Folder | What it holds |
|---|---|
| [`labs/`](labs) | the 47 labs: `labNN-MM.py`, `labNN-MM.R` and their outputs `*.py.out`, `*.R.out` |
| [`notebooks/`](notebooks) | one Python notebook (`.ipynb`) and one R Markdown file (`.Rmd`) per chapter |
| [`docs/`](docs) | the web page of each lab (GitHub Pages), opened by the QR codes |
| [`tools/`](tools) | the checks run on every change |

## Run the code

- **Python, no installation:** open a chapter notebook in Google Colab from the table below.
- **Python, locally:** Python 3 with `numpy` and `scipy` (`pip install -r requirements.txt`).
- **R:** R 4.3 or later; base R only, no packages. Open the `.Rmd` file in RStudio and run the chunks in order.

| Chapter | Python (Colab) | R | Labs |
|---|---|---|---|
| [ch01](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch01_labs.ipynb) | [`ch01_labs.Rmd`](notebooks/ch01_labs.Rmd) | 2 |
| [ch02](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch02_labs.ipynb) | [`ch02_labs.Rmd`](notebooks/ch02_labs.Rmd) | 2 |
| [ch03](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch03_labs.ipynb) | [`ch03_labs.Rmd`](notebooks/ch03_labs.Rmd) | 2 |
| [ch04](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch04_labs.ipynb) | [`ch04_labs.Rmd`](notebooks/ch04_labs.Rmd) | 3 |
| [ch05](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch05_labs.ipynb) | [`ch05_labs.Rmd`](notebooks/ch05_labs.Rmd) | 5 |
| [ch06](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch06_labs.ipynb) | [`ch06_labs.Rmd`](notebooks/ch06_labs.Rmd) | 4 |
| [ch07](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch07_labs.ipynb) | [`ch07_labs.Rmd`](notebooks/ch07_labs.Rmd) | 3 |
| [ch08](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch08_labs.ipynb) | [`ch08_labs.Rmd`](notebooks/ch08_labs.Rmd) | 3 |
| [ch09](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch09_labs.ipynb) | [`ch09_labs.Rmd`](notebooks/ch09_labs.Rmd) | 3 |
| [ch10](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch10_labs.ipynb) | [`ch10_labs.Rmd`](notebooks/ch10_labs.Rmd) | 4 |
| [ch11](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/ch11_labs.ipynb) | [`ch11_labs.Rmd`](notebooks/ch11_labs.Rmd) | 15 |
| [appA](https://colab.research.google.com/github/Soliman-Ghonimy/mathematical-statistics-part-1/blob/main/notebooks/appA_labs.ipynb) | [`appA_labs.Rmd`](notebooks/appA_labs.Rmd) | 1 |

## Checks

On every push, [GitHub Actions](.github/workflows/check.yml):
1. runs every lab in both languages (`tools/run_labs.py`) and requires the outputs to be exactly the
   committed ones, which are the outputs printed in the book;
2. requires R and Python to agree within the tolerance stated for each lab in `labs/labs.tsv`
   (simulations use different random generators in the two languages);
3. executes every notebook and compares each cell's output with the same files (`tools/check_notebooks.py`).

## Licence

The **code** in this repository is released under the [MIT licence](LICENSE).
The **text of the book** is not part of this repository and remains all rights reserved.

---

<div dir="rtl">

## بالعربية

هذا المستودع يرافق كتاب «أساسيات الاحتمالات والتوزيعات للهندسة وعلوم البيانات: النظرية والتطبيق» (أ.د. عبدالهادي نبيه البيومي، م. سليمان غنيمي).
في كل فصل مختبرات حاسوبية قصيرة، يُكتب كل منها بلغتي Python وR، وتُطبع مخرجاته بجانبه.
وهنا الكود نفسه ومخرجاته الفعلية، ورمز QR بجانب كل مختبر في الكتاب يفتح صفحته.

- **بلا تثبيت:** افتح دفتر الفصل في Google Colab من الجدول أعلاه.
- **R:** يكفي الإصدار 4.3 أو أحدث، بلا حزم إضافية؛ افتح ملف `.Rmd` في RStudio وشغّل الكتل بالترتيب.
- **الفحص الآلي:** عند كل تغيير يُشغَّل كل مختبر بلغتيه، ويُشترط أن تطابق مخرجاته المطبوع في الكتاب.

الكود مرخّص بترخيص MIT، أما نص الكتاب فليس في هذا المستودع، وحقوقه محفوظة.

</div>
