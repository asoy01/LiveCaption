"""Language of the control page. It switches between Japanese and English.

**The Japanese sentence itself is the key.** We do not use symbol keys such as
`msg.start`. There are two reasons.

1. The page markup and the JavaScript need no changes. Adding a table to this
   file is enough to make the page English
2. **A string with no translation stays in Japanese.** With symbol keys,
   `{{msg.start}}` would show up on the page. If that happens during a meeting,
   leftover Japanese is still easier to read

Replacement runs **from the longest key to the shortest**. The key "開始" also
appears inside "字幕の生成を開始した。", so starting with the short keys would
turn only a part of a long sentence into English.

The viewer page is in English already, so it is not handled here.
"""

from __future__ import annotations

LANGS = ("ja", "en")
DEFAULT = "ja"

# Japanese -> English. **Put only the strings that appear on the page here.**
# Comments in the code are not part of this table.
EN: dict[str, str] = {
    # --- Header ---
    "Live Captions ・ 操作": "Live Captions · Control",
    "生成: —": "Captions: —",
    "配信: —": "Tunnel: —",
    "文字を小さく": "Smaller text",
    "文字を大きく": "Larger text",
    "ドラッグで幅を変える": "Drag to change the width",
    "字幕を待っています…": "Waiting for captions…",

    # --- Caption generation ---
    "字幕の生成": "Caption generation",
    "開始するまで、": "Until you press start, ",
    "音は取り込まれず、文字起こしも翻訳もしない。":
        "no audio is read, and nothing is transcribed or translated.",
    "音は取り込まれず、認識も翻訳もしない。":
        "no audio is read, and nothing is transcribed or translated.",
    "会議に入る前に立ち上げておいてよい。":
        "You can launch it before you join the meeting.",

    # --- Delivery to participants ---
    "参加者への配信": "Delivery to participants",
    "配信を開始": "Start delivering",
    "経路": "Route",
    "Cloudflare（その場で配る）": "Cloudflare (hand out on the spot)",
    "Tailscale（前もって配る）": "Tailscale (hand out in advance)",
    "ホスト名が変わらないので、": "The host name never changes, so ",
    "会議のURLを前もって配れる。": "you can hand out a meeting URL in advance.",
    "tailnet 側の設定が1回だけ要る。": " It needs one setting on the tailnet side.",
    "準備は要らないが、": "No preparation is needed, but ",
    "URLは起動のたびに変わる。": "the URL changes every time you start it.",
    "前もって配ることはできない。": " You cannot hand it out in advance.",
    "閲覧URLのQRコード": "QR code for the viewer URL",
    "URLをコピー": "Copy the URL",
    "QRコードを保存": "Save the QR code",
    "このURLをQRで配る。参加者はブラウザで開くだけでよい。":
        "Hand out this URL as a QR code. People only open it in a browser.",

    # --- Coming up (the scheduler) ---
    # **No double quotes here either.** These strings go into JavaScript strings.
    "次にやること": "Coming up",
    "了解": "Got it",
    "いま止める": "Stop now",
    "次の予定を飛ばす": "Skip the next one",
    "待機中（予定は入っていない）": "Waiting (nothing scheduled)",
    "待機中": "Waiting",
    "動作中: ": "Running: ",
    "始めているところ: ": "Starting: ",
    "片付けているところ": "Shutting the meeting down",
    "無音まで ": "silence stop in ",
    "上限まで ": "cap in ",
    "（Zoomには入らない）": " (does not join Zoom)",
    "過ぎている": "overdue",
    "まもなく": "very soon",
    "あと ": "in ",
    " 時間 ": " h ",
    " 分": " min",
    "いま回している会議を止めた。": "Stopped the meeting that was running.",
    "次の予定を飛ばした。": "Skipped the next one.",
    "飛ばす予定が無い。": "There is nothing to skip.",

    # --- Short notes from the scheduler (carried on the status from schedule.py) ---
    # **A sentence that contains a number cannot go here.** Replacement works
    # on fixed sentences only. Numbers are printed to the terminal log instead.
    "本体を組み立てているところ": "Still starting up",
    "会議を選んだ": "Meeting selected",
    "配信を始めた": "Delivery started",
    "配信を始められなかった": "Could not start delivering",
    "Zoomに入った": "Joined Zoom",
    "Zoomに入れなかった（手で入れば字幕は出る）":
        "Could not join Zoom (captions still work if you join by hand)",
    "Zoomに入れない: ": "Cannot join Zoom: ",
    "Zoomから音が来ない。パスコード違いか、待機室で止まっているか、"
    "更新のダイアログが出ている可能性がある。画面を見ること。":
        "No sound is coming from Zoom. The passcode may be wrong, it may be "
        "stuck in the waiting room, or an update dialog may be open. "
        "Look at the screen.",
    "字幕を出している": "Captions are running",
    "生成が止められた": "Caption generation was stopped",
    "操作画面から止めた": "Stopped from the control page",
    "例外が出たので片付けた": "An error came up, so the meeting was shut down",
    "始まらなかったので片付けた": "It never started, so the meeting was shut down",
    "安全上限で止めた": "Stopped at the hard cap",
    "無音が続いたので止めた": "Stopped after a long silence",
    "会議が始まらないので止めた": "Stopped because the meeting never started",
    "会議から出された（ホストが終了した）":
        "Put out of the meeting (the host ended it)",
    "参加者が自分だけになった": "Nobody else was left in the meeting",
    "締めの言葉のあと発話が止まった":
        "The speech stopped after the closing words",
    "音声の入力を開けない: ": "Cannot open the audio input: ",
    "生成が始まらない。": "Caption generation does not start.",
    "会議を選べない: ": "Cannot select the meeting: ",
    "スケジューラで例外: ": "Error in the scheduler: ",

    # --- Schedule input ---
    "予定を保存した: ": "Schedule saved: ",
    "予定を保存": "Save the schedule",
    "予定なし": "not scheduled",
    "予定": "Schedule",
    "やめる": "Cancel",
    "毎週 ": "weekly ",
    "毎週": "Weekly",
    "Zoomの招待URLか会議番号（空なら自分では入らない）":
        "Zoom invitation URL or meeting number (empty: do not join)",
    "何分前から": "Minutes before",
    "無音で終了（分）": "Stop after silence (min)",
    "安全上限（分）": "Hard cap (min)",
    "予定の長さ（分、0は不明）": "Planned length (min, 0: unknown)",
    "Zoomのチャットに投げる": "Post to the Zoom chat",
    "投げている…": "Posting…",
    "URLとQRを投げた": "Posted the URL and the QR code",
    "URLを投げた（QRは送れなかった）": "Posted the URL (the QR code did not go)",
    "投げられない": "Cannot post",
    "投げる先のURLがまだ無い。": "There is no URL to post yet.",
    "いま入っている会議のチャットに、URLとQRを投げる。":
        "Post the URL and a QR code to the chat of the meeting you are in. ",
    "参加者全員に見える。": "Everyone in the meeting sees it. ",
    "予定の会議で毎回投げるなら、会議の管理で印を付ける。":
        "To post it every time for a scheduled meeting, tick the box on the Manage meetings tab.",
    "チャットの窓を出せない。会議に入っているか確かめること。":
        "Cannot open the chat window. Check that you are in a meeting.",
    "Zoomの会議の窓が無い。": "There is no Zoom meeting window.",
    "貼り付けの途中で、前面の窓が入れ替わった。":
        "Another window came to the front while pasting.",
    "ファイルを添付できなかった。URLだけは届いている。":
        "The file could not be attached. The URL did arrive.",
    "字幕が出たら、ZoomのチャットにURLとQRを投げる":
        "Post the URL and a QR code to the Zoom chat once captions start",
    "参加者全員にURLが見える。":
        "Everyone in the meeting sees the URL. ",
    "ホストがファイル送信を切っている会議では、URLだけが届く。":
        "In a meeting where the host has turned file sending off, only the URL arrives.",
    "この会議を自動で開始する（時刻が来たら配信を始める）":
        "Start this meeting automatically (deliver from the set time)",
    "自動で開始すると、人が見ていなくても字幕が外に出る。":
        "Running it automatically sends captions out with nobody watching.",
    "外に出せない内容の会議では印を付けないこと。":
        "Do not tick this for meetings whose content must not leave.",
    # --- Host URL ---
    "ホスト用URLを出す": "Show the host URL",
    "ホストにだけ送ること。参加者用のURLと取り違えないこと。":
        "Send it to the host only. Do not confuse it with the participants' URL.",
    "このURLを持つ人は、この会議の字幕をZoomに流し込める。":
        "Whoever holds this URL can push this meeting's captions into Zoom.",
    "この会議の経路を Tailscale にすると出る（Cloudflare では出さない）。":
        "It appears when this meeting's route is Tailscale (never with "
        "Cloudflare).",
    "配信の経路": "Delivery route",
    "経路は会議ごとに覚える。会議の管理でも選べる。":
        "Each meeting keeps its own route. You can also choose it under "
        "Meetings.",
    "　経路: Tailscale": "  route: Tailscale",
    "　経路: Cloudflare": "  route: Cloudflare",
    "もう一度受け付ける": "Accept one more",
    "ホスト用の受け口をもう一度開いた。": "The host page accepts a token again.",

    "　自動で開始": "  automatic",
    "　自動は切り": "  automatic off",
    "　Zoomに入る": "  joins Zoom",

    # --- Manage meetings (a separate page) ---
    "会議の管理": "Manage meetings",
    "会議ごとに別の閲覧URLを使う。": "Each meeting gets its own viewer URL.",
    "予定を入れておけば、時刻が来たときに自動で開始する。":
        "Enter a schedule and it runs by itself at that time.",
    "配信する会議: ": "Now delivering: ",
    "配信する会議": "Meeting being delivered",
    "操作画面に戻る": "Back to the control page",
    "作成 ": "created ",
    "配信中": "delivering",
    "編集": "Edit",
    "閉じる": "Close",
    "同じ曜日・同じ時刻で繰り返す": "Repeat on the same weekday at the same time",
    "Zoomの招待URLか会議番号。空なら自分では入らない":
        "Zoom invitation URL or meeting number. Empty: it does not join",
    "Zoomのリンク": "Zoom link",
    "参加者用": "Participants",
    "ホスト用": "Host",
    "出す": "Show",
    "失敗しました（": "Failed (",
    "本体が終わっただけ": "the app just stopped",

    # --- Meetings ---
    "会議": "Meetings",
    "会議ごとに別のURLを使う。": "Each meeting gets its own URL.",
    "配信するのは選んである1つだけで、": "Only the meeting you select is delivered, and ",
    "他の会議のURLは開けない。": "the other meetings' URLs do not open.",
    "会議の名前（例: 定例会議 9/25）": "Meeting name (for example: weekly meeting 9/25)",
    "追加": "Add",
    "削除": "Delete",
    "この会議を配信する": "Deliver this meeting",
    "会議のURLはいつでも作れる。Zoomのリンクと一緒に案内に載せられる。":
        "You can make a meeting URL at any time, and put it in the invitation "
        "next to the meeting link.",
    "前もってURLを配るには、上の経路を ": "To hand out a URL in advance, set the route above to ",
    " にすること。": ".",

    # --- Zoom captions ---
    "Zoom字幕": "Zoom captions",
    "APIトークン": "API token",
    "登録": "Register",
    "会議中にホストが取る。「字幕」→「∧」→「手動字幕の設定」で":
        'The host gets it during the meeting: "Captions" then the arrow, then '
        '"Manual captions setup". ',
    "手動字幕を有効にしてから、": "Turn manual captions on first,",
    "「APIトークンをコピー」。": 'then choose "Copy the API token".',
    "有効にしないとこの項目は出ない。":
        "The item does not appear until manual captions are on.",
    "入力欄は伏せ字で、登録すると空になる。":
        "The field is masked, and it clears after you register.",

    # --- Screen sharing ---
    "閲覧画面を自分で開く": "Open the viewer yourself",
    "外には出ない。": "It does not leave your tailnet. ",
    "自分で見るか、この画面を全画面にして画面共有する。":
        "Watch it yourself, or make it full screen and share your screen. ",
    "未公開の結果を扱う会議は、配信せずにこれで見せる。":
        "For a meeting with unpublished results, use this instead of the tunnel.",
    "操作画面のほうは共有しないこと。": "Do not share this control page. ",
    "共有するのは閲覧画面である。": "Share the viewer page instead.",
    "閲覧画面を開く": "Open the viewer page",
    "この画面は共有しないこと。": "Never share this page.",
    "共有するのは閲覧画面のほう。": "Share the viewer page instead.",

    # --- Meeting record ---
    "会議の記録": "Meeting record",
    "読める形 (.md)": "Readable (.md)",
    "原本 (.jsonl)": "Original (.jsonl)",
    "最新の記録: ": "Latest record: ",
    "確定した文: ": "Sentences: ",
    "まだ記録が無い。": "No record yet.",
    "記録は字幕PCの中に溜まる。": "The records stay on the caption PC. ",
    "落とせるのは最新の1本である。": "You can download the latest one.",
    "置き場を変えるなら .env の LIVECAPTION_SAVE_DIR。":
        "To change the folder, set LIVECAPTION_SAVE_DIR in .env.",
    "記録の受け口が用意できていない。": "The record control is not available.",
    "記録が読めない: ": "The record cannot be read: ",
    "フォルダを指定すること。": "Give a folder.",
    "絶対パスで指定すること。": "Give an absolute path.",
    "フォルダではない。": "That is not a folder.",
    "そのフォルダは作れない: ": "That folder cannot be created: ",
    "そのフォルダには書けない: ": "That folder cannot be written to: ",

    # --- Panel tabs, and the headings that were regrouped ---
    "いまの状態": "Right now",
    "この会議": "This meeting",
    "見せ方": "How people see it",
    "3つとも同時に使える。": "All three can run at the same time.",
    "ブラウザで見てもらう": "In a browser",
    "Zoomの字幕に流す": "Into the Zoom captions",
    "設定": "Setup",
    "音量メーターは「この会議」の側に出る。":
        "The level meter is on the This meeting tab.",
    "この会議をいま始める": "Start this meeting now",
    "配信": "Delivery",
    "字幕の生成": "Caption generation",
    "Zoomに入る": "join Zoom",
    "チャットに投げる": "post to the chat",
    "この会議を始める。進み具合は上に出る。":
        "Starting this meeting. The progress is shown above.",
    "いま会議を回している。先に「いま止める」を押すこと。":
        "A meeting is running. Press Stop now first.",
    "先に、配信する会議を選ぶこと。": "Pick the meeting to deliver first.",
    "会議の一覧が用意できていない。": "The meeting list is not available.",
    "本体がまだ動いていない。": "The engine is not running yet.",
    "予定の入力・追加・削除は、上の「会議の管理」で行う。":
        "Add, edit and delete meetings on the Manage meetings tab above. ",
    "向きは選んだ時点で切り替わる。": "The direction changes the moment you pick it. ",
    "起動中": "starting",
    "配信の失敗": "delivery failed",
    "送信中": "sending",
    "登録済み": "token set",

    # --- Audio input ---
    "音声の入力": "Audio input",
    "読み込み中…": "Loading…",
    "一覧を更新": "Refresh the list",
    "ファイル（--from-file）": "File (--from-file)",

    # --- Caption direction ---
    "字幕の向き": "Caption direction",
    "会議ごとに選ぶ。": "Choose it for each meeting. ",
    "選んだ時点で切り替わる。": "The change takes effect as soon as you pick it. ",
    "次の起動もこの向きで始まる。": "The next start uses the same direction. ",
    "逆の言語が混ざったときは、訳さずにそのまま出す。":
        "When the other language comes in, it is shown as it is, not translated.",
    "日本語 → 英語": "Japanese → English",
    "英語 → 日本語": "English → Japanese",

    # --- Glossary ---
    # **Replacement goes from the longest key.** Even if a short key is written
    # first, the longer key still wins.
    "用語集 ": "Glossary ",
    "用語集": "Glossary",
    "名前で絞り込む": "Filter by name",
    "全部選ぶ": "Select all",
    "全部外す": "Clear all",
    "アップロード": "Upload",
    "ダウンロード": "Download",
    # The key "削除" is already in the schedule part above (Manage meetings).
    # Do not add it again.
    "同じ名前があれば置き換える。": "A table with the same name is replaced. ",
    "ファイル名が表の名前になる。": "The file name becomes the table name. ",
    "いま使っている表を置き換えると、その場で読み直す。":
        "Replacing a table you are using reloads it right away.",
    "ファイルを選ぶこと。": "Choose a file first.",
    " を置いた。": " is in place.",
    " を削除した。": " is deleted.",
    " を削除する。戻せない。": " will be deleted. This cannot be undone.",
    "取っておくなら、先にダウンロードすること。":
        "Download it first if you want to keep it.",

    # --- VNC ---
    "VNCを起動した。用が済んだら停止すること。":
        "VNC is running. Stop it when you are done.",
    "VNCを停止した。": "VNC is stopped.",
    "起動": "Start",
    # The key "停止" is already in the caption generation part. Do not add it.
    # **But "停止中" must be added.** Without it, only "停止" is translated and
    # "中" is left behind.
    "停止中": "stopped",
    "動作中": "running",
    "　VNCクライアントからは ": "  From a VNC client, use ",
    "。**認証は無い。** 用が済んだら停止すること。":
        ". **There is no password.** Stop it when you are done.",
    "会議ソフトへのサインインと、自動参加が詰まったときに使う。":
        "Use it to sign in to the meeting client, or when joining gets stuck. ",
    "認証が無いので、常用しないこと。":
        "There is no password, so do not leave it running.",

    # --- Delay tuning ---
    "遅延の調整": "Delay tuning",
    "よく変えるものではない": "Not something you change often",
    ".env に保存": "Save to .env",
    "既定に戻す": "Reset to defaults",

    # --- Quitting the app ---
    # **On Docker this turns into a restart.** compose starts the container
    # again, so the app comes back about ten seconds after you press it. Put
    # the long keys first (replacement goes from the longest).
    "字幕アプリを再起動する。十数秒で戻ってくる。":
        "LiveCaption will restart. It comes back in a few seconds.",
    "再起動している。十数秒したら、この画面を開き直すこと。":
        "Restarting. Open this page again in a few seconds.",
    "止まったあと、十数秒で戻ってくる。様子がおかしいときに使う":
        "It comes back a few seconds after it stops. Use it when something looks wrong",
    "アプリの再起動": "Restart LiveCaption",
    "再起動": "Restart",
    "アプリの終了": "Quit LiveCaption",
    "音声の取り込みも文字起こしも止まる": "Audio capture and transcription both stop",

    # --- Status display ---
    "生成: 停止中": "Captions: stopped",
    "生成: 停止": "Captions: stopped",
    "生成: 中": "Captions: on",
    "音を取り込み、文字起こしと翻訳をしている":
        "Reading audio, transcribing and translating",
    "止まっている。音は取り込んでいない": "Stopped. No audio is being read",
    "停止中（音量は生成中に出る）":
        "Stopped (the level shows while captions are being made)",
    "音が来ていない": "No sound is arriving",
    "音が来ている（peak ": "Sound is arriving (peak ",
    "　取りこぼし ": "  dropped ",
    "Zoom: 送信中": "Zoom: sending",
    "Zoom: 停止中": "Zoom: stopped",
    "Zoom: 未登録": "Zoom: no token",
    "（失敗 ": " (failed ",
    "登録済み（会議 ": "Registered (meeting ",
    "トークン未登録": "No token yet",
    "送信 ": "sent ",
    " / 失敗 ": " / failed ",
    "**生成が止まっているので何も流れない**":
        "**Caption generation is stopped, so nothing is sent**",
    "配信: 停止中": "Tunnel: stopped",
    "配信: 起動中…": "Tunnel: starting…",
    "配信: 中": "Tunnel: on",
    "配信: 失敗": "Tunnel: failed",
    "配信: 停止": "Tunnel: stopped",
    "参加者が閲覧URLを開ける": "People can open the viewer URL",
    "cloudflared を起こしている": "Starting cloudflared",
    "cloudflared が無い": "cloudflared is not installed",
    "残さない（--no-save）": "Not saved (--no-save)",
    "残せていない: ": "Cannot save: ",
    " 文を記録した（終了時に読める形も書く）":
        " sentences recorded (a readable file is written at exit)",

    # --- Reconnecting transcription (2026-10-07) ---
    "文字起こしを繋ぎ直す": "Reconnect transcription",
    "配信とZoom字幕は止めない": "Delivery and the Zoom captions keep running",
    "自動で繋ぎ直した回数: ": "reconnected automatically: ",
    "文字起こしを繋ぎ直した。配信とZoom字幕はそのまま。":
        "Transcription reconnected. Delivery and the Zoom captions keep running.",
    "字幕の生成が止まっている。先に開始する。":
        "Caption generation is stopped. Start it first.",

    # --- Results of an action ---
    "字幕の生成を開始した。": "Caption generation started.",
    "字幕の生成を停止した。": "Caption generation stopped.",
    "選べない": "Cannot choose",
    "入力の一覧を取れない: ": "Cannot get the device list: ",
    "一覧を取り直した。": "The list was refreshed.",
    "入力を ": "Input set to ",
    " にした。": ".",
    "etc/glossary/ に .tsv が無い": "No .tsv file in etc/glossary/",
    "選ばれていない": "None selected",
    "　ほか ": "  and ",
    "文字起こしに渡す語 ": "Words sent to the recogniser ",
    " 語が上限で切り捨てられた。選ぶ表を減らすこと":
        " terms were cut by the limit. Use fewer tables",
    "当てはまる表が無い": "No table matches",
    "用語集の一覧を取れない: ": "Cannot get the glossary list: ",
    "用語集を ": "Glossary set to ",
    "(なし)": "(none)",
    "Zoomへは ": "Sent to Zoom as ",
    " として送る": "",
    "字幕の向きを取れない: ": "Cannot get the direction: ",
    "字幕の向きを変えた。": "Direction changed.",
    "既定 ": "default ",
    " 個を既定から変えている": " changed from the default",
    "保存先: ": "Saved to: ",
    "設定を取れない: ": "Cannot get the settings: ",
    " を ": " set to ",
    "既定値に戻した。": "Reset to the defaults.",
    ".env に保存した: ": "Saved to .env: ",
    "トークンを貼ること。": "Paste the token first.",
    "登録した。会議 ": "Registered. Meeting ",
    "。「開始」で送信を始める。": ". Press Start to begin sending.",
    "送信を開始した。": "Sending started.",
    "送信を停止した。": "Sending stopped.",
    "配信を始めている。URLが出るまで数秒かかる。":
        "Starting the delivery. The URL takes a few seconds.",
    "配信を止めた。閲覧URLは死んだ。":
        "The delivery is stopped. The viewer URL is dead.",
    "配信を止めた。閲覧URLには待ちの画面が出る。":
        "The delivery is stopped. The viewer URL now shows the waiting page.",
    "経路を選び、この会議の設定として保存した。配信を開始のボタンで始める。":
        "Route selected and saved for this meeting. Press Start delivering to "
        "begin.",
    "tailscale に設定させている": "letting tailscale set it up",
    "tailscale が使えない": "tailscale is not usable",

    # --- Meetings (sentences that the page builds by itself) ---
    # **Never put a double quote here.** The translated string ends up inside a
    # JavaScript string literal. A `"` closes that literal on the spot, and
    # **the whole control page script becomes a syntax error, so no button
    # works any more.** For the same reason, never write 「 or 」 inside a
    # JavaScript string (the symbol part below turns them into `"`). Put the
    # name after ": " instead of wrapping it in brackets.
    "配信する会議: ": "Now delivering: ",
    "会議の名前を入れること。": "Type a meeting name first.",
    "会議を作った: ": "Meeting created: ",
    "。配信する会議は変えていない。":
        ". The meeting being delivered has not changed.",
    "会議を消した: ": "Meeting deleted: ",
    "会議を消した。閲覧URLが要るので、新しい会議を1つ作った。":
        "Meeting deleted. A viewer URL is always needed, so a new meeting "
        "was created.",
    "この会議を消す: ": "Delete this meeting: ",
    "。このURLは開けなくなる。よろしいですか。":
        ". Its URL stops working. Are you sure?",
    "URLがまだ決まらない。Tailscale に繋がっているか確かめること。":
        "No URL yet. Check that Tailscale is connected.",
    "Cloudflare ではURLが配信のたびに変わる。配信を始めると出る。":
        "With Cloudflare the URL changes every time you deliver. It appears "
        "once you start delivering.",
    "前もって配るなら、経路を Tailscale にする。":
        " To hand it out in advance, set the route to Tailscale.",
    "クリップボードに書けない。選んであるので Ctrl+C を押すこと。":
        "Cannot write to the clipboard. The text is selected, so press Ctrl+C.",
    "コピーした": "Copied",
    "字幕アプリを終了する。よろしいですか。": "Quit LiveCaption. Are you sure?",
    "終了した。この画面を閉じる。": "Stopped. Closing this page.",
    "字幕アプリを終了した。": "LiveCaption has stopped.",
    "このタブは閉じてよい。": "You can close this tab.",
    "（ブラウザがタブを自動で閉じない設定になっている）":
        "(your browser does not close tabs by itself)",
    "終了した": "Stopped",
    "接続できません（": "Cannot connect (",
    "）。再試行 ": "). Retry ",
    "回目…": "…",

    # --- Descriptions that come from the server (the knobs in config.py) ---
    "秒。発話が途切れてから、文末記号が無くても確定させるまで。"
    "実測の delta 間隔の p99 が 2.57 秒なので、下げると話の途中で切る":
        "Seconds to wait after speech stops before finalising a sentence without "
        "an end mark. The measured p99 gap is 2.57 s, so a lower value cuts "
        "sentences in the middle",
    "秒。無音がこれだけ続いたら、確定を待たずに翻訳を投げる。"
    "当たれば約0.9秒早く出る。0 で止める":
        "Seconds of silence after which the translation is sent without waiting "
        "for the sentence to be final. When it matches, the caption appears about "
        "0.9 s earlier. 0 turns it off",
    "文字。日本語がこれより長くなったら強制的に切る。"
    "字幕が速すぎて読めないときは下げる":
        "Characters. A sentence longer than this is cut. Lower it when the "
        "captions go by too fast to read",
    "秒。Zoomへ1行ずつ送る間隔。字幕の窓は最小4行しかない。"
    "閲覧画面には効かない":
        "Seconds between lines sent to Zoom. The caption window is only four "
        "lines. It does not apply to the viewer page",

    # --- Sentences returned to the page when something fails ---
    "用語集の受け口が用意できていない。": "The glossary control is not available.",
    "設定の受け口が用意できていない。": "The settings control is not available.",
    "音声の受け口が用意できていない。": "The audio control is not available.",
    "生成の受け口が用意できていない。": "The caption control is not available.",
    "字幕の向きの受け口が用意できていない。": "The direction control is not available.",
    "トンネルの受け口が用意できていない。": "The tunnel control is not available.",
    "用語集が無い: ": "No such glossary table: ",
    "先にトークンを入れること。": "Enter the token first.",
    "言語が違う: ": "Unknown language: ",
    "字幕の向きが違う: ": "Unknown caption direction: ",
    " のどちらか。": " is what you can use.",
    " のどれか。": " is what you can use.",
    "は小さすぎる（": " is too small (",
    " 以上にすること）。": " or more).",
    "」は数字として読めない。": '" is not a number.',
    "は変えられる設定ではない。": " is not a setting you can change.",
    "--dry-run で起動しているので、Zoomへは送らない。"
    "送るなら --dry-run を外して起動し直すこと。":
        "Started with --dry-run, so nothing is sent to Zoom. "
        "Restart without --dry-run to send.",
    "--from-file で起動しているので、入力は選べない。":
        "Started with --from-file, so the input device cannot be changed.",

    # --- Short words that appear on their own. **Only what is left after the
    #     long keys have been replaced matches here** ---
    "元の言語を表示": "Show original language",
    # --- Stopping closes the outputs as well ---
    "配信とZoom字幕も一緒に止まる": "Delivery and the Zoom captions stop with it",
    "字幕の生成・配信・Zoom字幕を止めた。":
        "Stopped caption generation, delivery and the Zoom captions.",
    "字幕の生成と配信を止めた。閲覧URLは死んだ。":
        "Stopped caption generation and delivery. The viewer URL is dead.",
    "字幕の生成と配信を止めた。閲覧URLには待ちの画面が出る。":
        "Stopped caption generation and delivery. The viewer URL now shows the waiting page.",
    "字幕の生成とZoom字幕を止めた。":
        "Stopped caption generation and the Zoom captions.",

    "訳す前の言葉を、訳文の上に小さく出す":
        "Show the words as spoken, small, above each translation",
    " 語": " terms",
    "字幕": "Captions",
    "開始": "Start",
    "停止": "Stop",
    "終了": "Quit",

    # --- Symbols. **They are the shortest, so they are replaced last** ---
    # After the long keys have been applied, the only thing left is the symbols
    # used as separators.
    "（": "(",
    "）": ")",
    "「": '"',
    "」": '"',
    "。": ". ",
    "、": ", ",
    "　": " · ",   # full-width space that joins status items
}

# **Replace from the longest key.** If a short key goes first, only a part of a
# long sentence becomes English.
_ORDER = sorted(EN, key=len, reverse=True)


def apply(text: str, lang: str) -> str:
    """Turn a string into the given language. For `ja` it does nothing."""
    if lang != "en" or not text:
        return text
    for ja in _ORDER:
        if ja in text:
            text = text.replace(ja, EN[ja])
    return text


def apply_json(obj, lang: str):
    """Translate a nested structure that is returned as JSON, all at once.

    **Never use this on the captions themselves.** The content of the meeting
    must not be translated. Use it only on the endpoints that return status or
    descriptions (`_send_json` in `web.py`).
    """
    if lang != "en":
        return obj
    if isinstance(obj, str):
        return apply(obj, lang)
    if isinstance(obj, dict):
        return {k: apply_json(v, lang) for k, v in obj.items()}
    if isinstance(obj, list):
        return [apply_json(v, lang) for v in obj]
    return obj


def remaining_japanese(text: str) -> list[str]:
    """Return the Japanese that was left untranslated.

    `scripts/check_ui_lang.py` uses this.
    """
    import re

    return sorted(set(re.findall(r"[ぁ-んァ-ヶ一-龥々]+", text)))
