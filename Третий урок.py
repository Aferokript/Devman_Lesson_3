import smtplib
import os
from dotenv import load_dotenv
load_dotenv()
website_url = "https://dvmn.org/profession-ref-program/alberto.cardinale/ufh22/"
my_name= "Кирилл"
friend_name = "Дима"
email_from = "devmanorg@yandex.ru"
email_to = "devmanorg@yandex.ru"
subject = "Девман"
message = """ From: {0}
To: {1}
Subject: {2}
Content-Type: text/plain; charset="UTF-8";

Привет, %friend_name%! %my_name% приглашает тебя на сайт %website%!

%website% — это новая версия онлайн-курса по программированию. 
Изучаем Python и не только. Решаем задачи. Получаем ревью от преподавателя. 

Как будет проходить ваше обучение на %website%? 

→ Попрактикуешься на реальных кейсах. 
Задачи от тимлидов со стажем от 10 лет в программировании.
→ Будешь учиться без стресса и бессонных ночей. 
Задачи не «сгорят» и не уйдут к другому. Занимайся в удобное время и ровно столько, сколько можешь.
→ Подготовишь крепкое резюме.
Все проекты — они же решение наших задачек — можно разместить на твоём GitHub. Работодатели такое оценят. 

Регистрируйся → %website%  
На курсы, которые еще не вышли, можно подписаться и получить уведомление о релизе сразу на имейл.""".format(email_from, email_to, subject)

message = message.replace('%website%', website_url)
message = message.replace('%friend_name%', friend_name)
message = message.replace('%my_name%',my_name)
server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
server.login(os.environ['LOGIN'], os.environ['PASSWORD'])
message = message.encode()
server.sendmail(email_from, email_to, message)
server.quit()


