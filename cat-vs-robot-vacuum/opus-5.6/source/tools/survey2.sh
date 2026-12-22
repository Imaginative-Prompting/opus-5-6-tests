#!/bin/zsh
# survey2.sh : one early look at every fight and ending shot, in two short tickets
cd ${0:a:h}/..
tools/survey.sh s220:15-15 s230:19-19 s240:21-21 s260:25-25 s270:19-19 s280:23-23 s310:21-21 s320:17-17 s330:31-31 s340:23-23 s350:23-23 s400:27-27
tools/survey.sh s265:13-13 s290:17-17 s300:15-15 s305:11-11 s360:25-25 s370:27-27 s410:17-17 s430:31-31 s450:41-41 s460:41-41 s470:75-75
rm -f data/holdkeep; : > data/hold.txt
