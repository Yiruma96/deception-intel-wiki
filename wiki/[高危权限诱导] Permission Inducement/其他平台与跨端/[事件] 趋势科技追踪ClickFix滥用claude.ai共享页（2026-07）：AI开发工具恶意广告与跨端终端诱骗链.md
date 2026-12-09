# [事件] 趋势科技追踪ClickFix滥用claude.ai共享页（2026-07）：AI开发工具恶意广告与跨端终端诱骗链

* **攻击类型**：社会工程学诱导自执行（ClickFix / FileFix） · 恶意搜索广告投递与信息窃取
* **活跃时间与地区**：ClickFix 手法自 2024 年初持续活跃；TrendAI Research 于 2026 年 6 月确认滥用 `claude.ai` 共享页的新型行动（报告于 2025 年 9 月 5 日首发、2026 年 7 月 8 日更新）· 受害者集中于亚太地区（日本位列高发地区前列），跨 Windows、macOS 与 Linux 均有类案报告
* **涉事软件与样本**：滥用合法 AI 服务 `claude.ai` 对话共享路径（`claude[.]ai/share/{id}?gad_source=1&gad_campaignid={id}`），并广泛仿冒 Cloudflare 验证页、Google Meet、Google Sheets、GitHub、Word/Excel、Facebook 与 Booking.com 等服务；ClickFix 关联载荷涵盖 `Lumma Stealer`、`AsyncRAT`、`Danabot`、`DarkGate`、`NetSupport RAT` 及浏览器凭据/加密钱包窃密木马；原文未披露样本哈希。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：AI 工具搜索恶意广告与多渠道社工引流

* **行为序列与强迫交互**：
  1. 在 2026 年 6 月监测到的行动中，攻击者针对搜索「Claude AI」等 AI 开发工具的用户投放恶意搜索广告，借合法广告网络实现精准引流。
  2. 泛化 ClickFix 变体还通过含 HTML 附件的钓鱼邮件、仿冒 Google Sheets 或 GitHub 漏洞告警邮件、紧急软件更新通知，以及被入侵 WordPress 站点伪造浏览器更新或 Google Meet 麦克风故障提示等方式触达目标。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼邮件主题例示】**
> * `"重要：ソフトウェアをアップデートしてください"`（重要：请更新软件）

#### 阶段 2：借合法 `claude.ai` 共享页与伪人机验证页增信

* **行为序列与强迫交互**：
  1. 点击恶意广告后，受害者跳转至真实托管于 `claude.ai` 合法域名下的共享聊天页面，页面伪装成官方技术支持团队并提供看似正规的标题与免责声明，使受害者仅凭地址栏域名难以察觉异常。
  2. 经典 ClickFix 变体则弹出高仿 Cloudflare 人机验证（CAPTCHA）或应用报错窗口，并在访问页面期间于后台静默将恶意下载执行指令写入系统剪贴板。
* **真实诱骗原话 / 界面文案**：

> **【仿冒 Cloudflare 验证弹窗原文（源自报告实景截图）】**
> * `"Security by Cloudflare"`（Cloudflare 安全防护）
> * `"Let us know you're human, please complete steps: 1. Press Win + R / 2. Press Ctrl + V / 3. Press Enter For Verification"`（请完成以下步骤以证明您是人类：1. 按下 Win + R；2. 按下 Ctrl + V；3. 按下 Enter 进行验证）
> * `"You will observe and agree: I am not a robot ... Cloudflare Verification ID:"`（您将遵循并同意：我不是机器人……Cloudflare 验证 ID：）
>
> **【原文转述话术】**
> * 伪造报错或验证界面要求用户「解決するには（ボットではないことを証明するには）このステップを実行してください」（为解决此问题/证明您不是机器人，请执行以下步骤）；`claude.ai` 共享页则以类似官方支持团队的口吻展示「ターミナルを開いてコマンドを貼り付ける詳細な手順」（打开终端并粘贴命令的详细步骤）。

![阶段 2 实景（报告原图）：仿冒 Cloudflare 人机验证界面，以三步快捷键指引诱导用户粘贴执行剪贴板脚本](../../assets/report_screenshots/p1_perm/www-trendmicro-com-e43b8f2383_2505c03b.png)

#### 阶段 3：诱导用户在系统运行框或终端中手动粘贴执行

* **行为序列与强迫交互**：
  1. 在 `claude.ai` 共享页场景中，受害者按页面步骤手动打开终端并粘贴运行预设指令。
  2. 在标准 ClickFix 与衍生 FileFix 场景中，页面分别引导用户按下 `Win+R` → `Ctrl+V` → `Enter` 调用 PowerShell 等原生命令行，或点击「Open File Explorer」后按 `Ctrl+L` 将剪贴板指令粘贴至资源管理器地址栏执行；因由用户亲自借系统原生工具触发，易规避传统安全告警（macOS 与 Linux 端亦出现同类终端粘贴诱骗案例）。
* **真实诱骗原话 / 界面文案**：

> **【FileFix 钓鱼页面交互按钮原文】**
> * `"Open File Explorer"`（打开文件资源管理器）

#### 阶段 4：恶意载荷部署与敏感凭据收割

* **行为序列与强迫交互**：
  1. 受害者执行命令后，系统解释器从远端拉取并运行恶意载荷；在 `claude.ai` 共享页行动中，受感染终端随即被窃取浏览器认证凭据与加密货币钱包数据。
  2. 在更广泛的 ClickFix 攻击链中，还观测到投递 `Lumma Stealer`、`AsyncRAT`、`Danabot`、`DarkGate` 与 `NetSupport RAT` 等木马，用于窃取凭据与私密文件、记录键盘输入及建立持久远程控制。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ClickFix（クリックフィックス）とは？ 多様な攻撃に悪用されるソーシャルエンジニアリングの手口 - Trend Micro](https://www.trendmicro.com/ja_jp/jp-security/25/i/securitytrend-20250905-01.html)
