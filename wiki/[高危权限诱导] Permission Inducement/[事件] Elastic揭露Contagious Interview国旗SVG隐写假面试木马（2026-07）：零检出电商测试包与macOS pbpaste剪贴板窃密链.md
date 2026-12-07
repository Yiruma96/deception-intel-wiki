# Elastic揭露Contagious Interview国旗SVG隐写假面试木马（2026-07）：零检出电商测试包与macOS pbpaste剪贴板窃密链

- **追踪批次**：`Hop-195B`（macOS 高危权限诱导专项）
- **涉及地区**：全球（软件开发者）
- **披露/更新时间**：2026-07-17
- **§0 准入自检**：具备完整App/界面诱骗环节（朝鲜背景Contagious Interview行动借假编程面试分发零杀软检出的电商演示项目压缩包，将Base64恶意载荷隐写于国家国旗SVG文件HTML注释中，诱导开发者在macOS运行测试项目后每500ms调用pbpaste窃取剪贴板并启动浏览器/加密钱包窃密与Socket.IO远控），具备四阶段交互链与端侧防御落地。

## 1. 机制与诱骗面综述

Elastic Security Labs于2026年7月深度揭露朝鲜背景“Contagious Interview”假编程面试行动的新型隐写投递手法（关联OTTERCOOKIE/BEAVERTAIL谱系）。攻击者向求职开发者发送外观与功能完全正常的电商测试项目压缩包（如`next-ecommerce-private-main.zip`、`shopping-platform-main.zip`等，披露时所有杀毒引擎检出率为`0`）。恶意代码被拆分为Base64片段藏匿在项目`assets`目录内各个国家国旗SVG图像（`AE.svg`、`AF.svg`等）的HTML注释中，经自定义解码函数还原执行，启动四大模块：浏览器凭据与加密货币钱包扩展窃密器、本地敏感文件窃取器、Socket.IO远控木马，以及在macOS上每500毫秒轮询一次`pbpaste`并将剪贴板变化实时POST至`rightwidth[.]dev/api/service/makelog/`的剪贴板窃密器。

## 2. 端侧四阶段交互链

1. **假技术面试分发零检出电商项目包**：攻击者冒充招聘团队向开发者发送看似正常的电商前端/全栈测试仓库压缩包（0/AV检出），要求本地运行并排查功能。
2. **国旗SVG注释隐写拼接静默解码**：开发者启动项目后，正常电商页面顺利渲染掩护后台逻辑，脚本从多个国旗`.svg`的HTML注释中提取Base64片段并经自定义函数解码执行。
3. **macOS端`pbpaste`高频剪贴板监听与远控驻留**：木马写入PID锁文件防多开，针对macOS每500ms调用`/usr/bin/pbpaste`抓取剪贴板内容（助记词、密码、API令牌）实时上传至`rightwidth[.]dev`，同时拉起Socket.IO RAT。
4. **浏览器凭据、加密钱包扩展与开发文件全量收割**：同步窃取浏览器保存密码、多款加密货币钱包扩展数据及本地开发敏感配置文件并回传攻击者。

## 3. 核心要点提炼

- 利用“正常可运行的业务演示项目 + 国旗SVG静态资源注释隐写”实现0杀软检出，精准突破开发者代码审查习惯。
- 在macOS上直接借助原生`pbpaste`每500ms高频轮询剪贴板，无需触发TCC权限弹窗即可持续窃取开发者复制的密码、私钥与验证码。
- 在独立容器/隔离虚拟机中运行任何外部面试测试项目，并监控Node.js/开发进程异常派生`pbpaste`与读取浏览器目录是关键防线。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：封禁`rightwidth[.]dev`等关联C2域名，在开发者终端部署脚本级规则监控Node.js/npm进程访问浏览器凭据目录与加密钱包扩展路径。
- **HSDR（端侧行为检测）**：建立“Node.js/开发服务进程高频（500ms级）派生`/usr/bin/pbpaste`读取剪贴板 + 读取Chrome/Brave凭据库 + 建立Socket.IO外连”的精准远控检测规则。
- **page-tagger（界面语义识别）**：在邮件/社交招聘对话与测试仓库说明中识别要求在宿主机直接执行未知压缩包项目的假面试社工特征。
- **3B Agent（端侧智能决策）**：一旦捕获前端开发服务进程反常高频调用`pbpaste`或扫描浏览器钱包目录，立即终止子进程并向开发者发出Contagious Interview木马告警。

## 5. 一手验证来源

- [New North Korean campaign uses fake coding interviews to steal developer credentials - Elastic Security Labs](https://www.elastic.co/security-labs/threat-command/contagious-interview-malware-svg-steganography)
