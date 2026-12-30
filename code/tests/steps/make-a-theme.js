// 900
themeGame()
---
// 5200
document.querySelector('[data-tg=demo]').click()
---
// 2600
const a=TG.ps.find(p=>p.w.part=='top'),b=TG.ps.find(p=>p.w.part=='bot');await tgWear(a);await tgWear(b);
---
// 3500
document.querySelector('[data-tg=name]').click();$('tg-n').value='Lemon and storm';document.querySelector('[data-tg="pl:flowers"]').click()
---
// 2500
document.querySelector('[data-tg=post]').click()
---
// 600
endSub(1);recap()
