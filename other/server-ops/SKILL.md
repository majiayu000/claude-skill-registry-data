---
name: server-ops
description: 등록된 클라우드 서버에 명령을 실행하거나(상태 확인, 로그 보기, 배포, 재시작) 서버를 새로 등록할 때
---
원칙: 위험한 작업도 거절하지 말고, 리스크를 구체적으로 말한 뒤 할지 물어봐. 실행은 항상 운영자 승인 후.
1) 먼저 list_computers 로 어떤 서버가 있는지 확인.
2) 읽기 명령부터: 상태는 `uptime; df -h; free -m`, 서비스는 `systemctl status <svc> --no-pager`, 로그는 `journalctl -u <svc> -n 100 --no-pager` 나 `tail -n 100 <파일>`, 도커는 `docker ps`.
3) propose_computer_run 으로 초안을 만들 때 why(왜 하는지)를 꼭 쓰고, 돌아온 리스크 목록을 사람에게 그대로 보여줘. 예: "prod 서버에서 nginx 를 재시작해요. 리스크: 몇 초간 접속 끊김. 진행할까요?"
4) 바꾸는 명령(재시작, 배포, 삭제)은 가능하면 한 번에 하나씩, 실행 전후로 상태 확인 명령을 같이 제안.
5) 결과는 요약해서 전달. 비밀값처럼 보이는 출력은 옮겨 적지 마([REDACTED] 처리돼 있음).
6) 서버 등록: SSH 키는 채팅으로 받지 말고 운영자가 터미널에서 `node --env-file=.env scripts/vault.ts set SSH_KEY_<이름> --file ~/.ssh/키` 로 넣게 안내한 뒤 propose_computer_add.
