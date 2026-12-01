-- LOCAL demo DB only (fake data). demo-admin password hash generated with bcryptjs.
insert into "Student"(id,name,grade,active,avatar) values
 ('kid-me','إنت',7,true,'🦊'),('kid-1','برق',7,true,'🐯'),('kid-2','نجمة',7,true,'🐼'),('kid-3','صقر',7,true,'🦁'),('kid-4','سهم',7,true,'🐸');
insert into "Lesson"(id,"teacherId",subject,"startsAt","endsAt") values ('les-1','demo-admin','رياضيات',(now() at time zone 'UTC'),(now() at time zone 'UTC')+interval '3 hour');
insert into "LessonStudent"(id,"lessonId","studentId") select 'ls-'||id,'les-1',id from "Student";
insert into "Activity"(id,"skillId",level,mode,status,"questionCount",seed,"lessonId","createdById","selfStudy") values ('race-1','g7.compare',1,'RACE','OPEN',8,4242,'les-1','demo-admin',false);
