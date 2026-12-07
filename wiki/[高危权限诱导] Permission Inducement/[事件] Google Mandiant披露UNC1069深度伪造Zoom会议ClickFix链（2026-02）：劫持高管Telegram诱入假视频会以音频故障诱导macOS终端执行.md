# Google Mandiant披露UNC1069深度伪造Zoom会议ClickFix链（2026-02）：劫持高管Telegram诱入假视频会以音频故障诱导macOS终端执行

- **追踪批次**：`Hop-193B`（macOS 高危权限诱导专项）
- **涉及地区**：全球（加密货币与Web3行业）
- **披露/更新时间**：2026-02-09
- **§0 准入自检**：具备完整App/界面诱骗环节（UNC1069劫持加密企业高管Telegram账号发送Calendly预约链接，将受害者引入自建高仿Zoom站点zoom[.]uswe05[.]us播放疑似Deepfake CEO视频，制造虚假音频故障弹窗提供macOS专属终端排障命令实施ClickFix攻击），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Google Cloud旗下Mandiant于2026年2月披露国家级/高级威胁集群`UNC1069`针对加密货币行业企业与个人实施的AI社工与ClickFix复合攻击。攻击者先接管某加密公司高管的真实Telegram账号，与目标建立信任后发送Calendly日程链接预约30分钟视频会；会议链接实际指向攻击者搭建的高仿Zoom站点`zoom[.]uswe05[.]us`。受害者入会后在画面中看到疑似由AI Deepfake生成的另一家加密企业CEO视频，紧接着假会议页面制造“音频异常/听不到声音”故障场景，弹出针对macOS与Windows双端定制的“故障排查命令”界面，诱骗Mac用户在Terminal中粘贴执行内嵌恶意加载指令的命令行。

## 2. 端侧四阶段交互链

1. **高管Telegram账号劫持与Calendly预约背书**：UNC1069冒用被盗的真实行业高管Telegram主动寒暄并发送Calendly链接，建立极高社交信任度。
2. **假Zoom会议与疑似Deepfake高管视频诱骗**：受害者打开伪装域名`zoom[.]uswe05[.]us`，看到逼真的会议界面与疑似深度伪造的CEO视频画面，彻底打消戒心。
3. **制造假音频故障触发macOS ClickFix排障**：假会议室故意制造“无法听到声音/麦克风权限异常”假象，在页面展示分平台的“一键音频修复命令”，诱使Mac用户复制粘贴至Terminal运行。
4. **终端自执行绕过Gatekeeper植入远控与窃密载荷**：隐藏在排障命令序列中的恶意指令直接绕过浏览器下载隔离与Gatekeeper审查，触发后续窃密与持久化感染链。

## 3. 核心要点提炼

- 将“真实高管账号劫持 + Deepfake视频会议 + 假Zoom音频故障 + macOS ClickFix终端排障”四重高阶社工叠加，代表国家级团伙对macOS端侧信任边界的极限突破。
- 即使受过常规安全培训的Web3高管与工程师，在实时视频会议的社交紧迫感下也极易顺手执行页面给出的“音频修复命令”。
- 任何视频会议网页（无论看起来多逼真）均绝不会要求用户打开macOS Terminal运行排障命令。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：封禁仿冒Zoom域名模式（如`zoom[.]uswe05[.]us`类组合域），在macOS端部署Terminal粘贴恶意命令实时阻断与未知脚本执行管控。
- **HSDR（端侧行为检测）**：建立“浏览器访问非官方视频会议域 -> 剪贴板写入含多段Shell/网络拉取命令 -> Terminal立即执行下载脚本并访问钥匙串/钱包”的高危联动告警。
- **page-tagger（界面语义识别）**：识别仿冒Zoom/Teams/Meet会议界面中弹出“音频/摄像头修复需打开Terminal执行命令”的高危社工排障弹窗。
- **3B Agent（端侧智能决策）**：在macOS用户于视频会议期间向Terminal粘贴来自浏览器的命令行时，强制弹出高危防诈拦截卡片并提示核验会议域名真伪。

## 5. 一手验证来源

- [UNC1069 Targets Cryptocurrency Sector with New Tooling and AI-Enabled Social Engineering - Google Cloud Blog (Mandiant)](https://cloud.google.com/blog/topics/threat-intelligence/unc1069-targets-cryptocurrency-ai-social-engineering)
