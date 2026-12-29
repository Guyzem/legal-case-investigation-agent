# Legal Case Investigation Agent

פרויקט בונוס בקורס AI Implementer — שיעור 9: Design, Place, Manage, Test & Eval.

סוכן AI שמסייע לעורכי דין ולמתמחים להכין תיק חקירה מבוסס ראיות ממסמכי תיק אזרחי/מסחרי בעברית: מצאי מסמכים, ציר זמן, ממצאים, ציטוטים, סתירות ושאלות פתוחות. הוא אינו נותן ייעוץ משפטי או מסקנות משפטיות.

**סטטוס:** ארכיטקטורת המוצר המלא היא אפיון בלבד. קיים POC של הסוכן ב-Claude Managed Agents שהורץ ידנית על מסמכים סינתטיים. ה-Backend, ה-Dashboard, מסד הנתונים, האחסון הייעודי וה-Memory Store של ארכיטקטורת היעד לא מומשו במסגרת המטלה. לא בוצע Deployment למוצר.

## מפת ההגשה

| שלב | מה בוצע | תוצרים |
|---|---|---|
| 1. Design | הגדרת צורך, משתמשים, גבולות, תהליך, רכיבי סוכן ו-Definition of Done | [SPEC](SPEC.md), [Design Review](DESIGN_REVIEW.md), [Architecture](Architecture.md) |
| 2. Place | הבחנה בין סביבת ה-POC המנוהלת לבין ארכיטקטורת היעד; בחירה בין Real-time, Background ו-Scheduled | [Place](PLACE.md), [הגדרות POC היסטוריות](AGENT_CONFIG.md) |
| 3. Manage | הוראות עבודה ל-Claude Code, תהליך אישור לפני שינויים, ענפים, Issues, Kanban, Milestones ו-Pull Requests | [CLAUDE.md](CLAUDE.md), [Practice.md](Practice.md), [Issues](https://github.com/Guyzem/legal-case-investigation-agent/issues), [Projects](https://github.com/Guyzem/legal-case-investigation-agent/projects), [Milestones](https://github.com/Guyzem/legal-case-investigation-agent/milestones), [Pull Requests](https://github.com/Guyzem/legal-case-investigation-agent/pulls?q=is%3Apr) |
| 4. Test & Eval | בדיקות תיעוד, בדיקות Grader ב-Python, CI והרצת Eval על סוכן אמיתי עם קלט סינתטי, תיקון והרצה חוזרת | [Evals](EVALS.md), [Test Report](TEST_REPORT.md), [Output Contract](OUTPUT_CONTRACT.md), [GitHub Actions](https://github.com/Guyzem/legal-case-investigation-agent/actions) |

## תרגול Test & Eval בפועל

E01 בודק ציטוט מדויק מ-D01 ואת מבנה evidence.csv.

| | Run 001 | Run 002 |
|---|---|---|
| תוצאת E01 | FAIL — מבנה הפלט לא תאם | PASS — הבדיקה הדטרמיניסטית |
| ציטוטים תואמים למקור (בדיקה של הפלט שנמסר) | 3 מתוך 3 (בלוג) | 6 מתוך 6 (בקובץ CSV) |
| מבנה | שמות עמודות שונים ושדה חסר | שמונה העמודות לפי החוזה |

לאחר Run 001 הוגדר חוזה פלט, מנגנון הבדיקה הוחמר והפרומפט עודכן בפלטפורמה לפי דיווח בעל הפרויקט. Run 002 עבר את ה-Grader על קובץ הפלט שהורד בפועל. זהו מקרה בדיקה אחד שעבר פעם אחת, **לא הוכחה לאמינות מלאה או לכל איכויות הדוח**. גרסת הסוכן המדויקת לא אומתה מהלוג; נדרשות בדיקות נוספות וסקירה מקצועית.

- [Run 001](evals/E01/RUN_001.md)
- [Run 002](evals/E01/RUN_002.md)
- [E01 — הוראות שחזור](evals/E01/README.md)

## בדיקות מקומיות

```bash
python tests/validate_project.py
python evals/E01/grade.py --self-test
```

ה-CI מריץ בדיקות אלה אוטומטית. 13 בדיקות ה-Grader עם נתונים סינתטיים אינן 13 בדיקות של הסוכן עצמו. להפעלת E01 על פלט אמיתי, יש לעקוב אחר הוראות השחזור לעיל. E02–E10 עדיין מתוכננות.

## גבולות ההגשה

- מסמכים סינתטיים בלבד; הפלט מחייב סקירת עורך דין.
- [Issue #1](https://github.com/Guyzem/legal-case-investigation-agent/issues/1) מתעד את פערי התיעוד והצורך באימות מלא של תצורת ה-POC.
- **Deployment מחוץ להיקף ההגשה**, בהתאם לדרישות השיעור.
