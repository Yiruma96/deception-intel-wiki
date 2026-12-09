# [事件] Apple Platform Security《iPhone Text Message Forwarding》：跨端短信同步使失陷Mac获完全磁盘访问后可通杀手机OTP

* **攻击类型**：高危权限诱导 / 跨端短信同步信任链扩展与 macOS 完全磁盘访问（Full Disk Access, FDA）TCC 权限诱骗分析（依据 Apple iPhone 短信转发在启用双重认证后于“信任圈”内自动注册并加密转发运营商 SMS 短信的机制，揭示 macOS 木马诱骗获取完全磁盘访问权限后直接读取 `~/Library/Messages/chat.db` 跨端收割手机端银行与平台短信动态验证码 OTP 的攻击路径）
* **活跃时间与地区**：2021 年 2 月（Apple Platform Security 文档收录周期）至今 · 全球范围（适用登录同一 Apple Account 的 iPhone、iPad、Mac 与 Apple Vision Pro 设备；原文为 Apple 官方平台安全架构文档，未披露单一案件发案数或涉案金额）
* **涉事软件与样本**：对照基准为 Apple 连续互通（Continuity）中的 iPhone 短信转发机制（涉及同一 Apple Account 登录 iMessage 服务、双重认证开启时“信任圈” Circle of Trust 自动注册、未开启双重认证时的随机六位数字验证码校验、与 iMessage 同等级别的端到端加密转发通道及“信息”本地数据库 `~/Library/Messages/chat.db`、macOS TCC 完全磁盘访问权限面板）；潜在滥用载体为通过伪装安装向导或假系统故障提示诱导用户勾选放行“完全磁盘访问”权限的 macOS 窃密或远控木马（原文未披露具体恶意样本包名、域名或哈希）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：同账号“信任圈”自动注册与运营商 SMS 短信跨端同步落盘

* **行为序列与强迫交互**：
  1. 根据 Apple 官方《iPhone Text Message Forwarding security》文档，当用户的 iPhone 与 Mac、iPad 或 Apple Vision Pro 使用同一 Apple Account 登录 iMessage 服务并开启短信转发时，iPhone 接收到的传统运营商 SMS 短信（涵盖银行动态验证码、支付确认码与账号找回码）会自动加密并转发至已注册的关联设备。
  2. 文档明确指出，若该 Apple Account 已启用双重认证（Two-Factor Authentication），“信任圈（Circle of Trust）”内的各台关联设备将**自动完成注册**（仅在未启用双重认证时才需在各台设备上输入 iPhone 生成的随机六位数字验证码进行人工确认）；从关联设备回复的短信亦经同一安全通道传回 iPhone 后由蜂窝网络发出。这意味着只要日常开启了该便利功能，发往受害者手机的敏感短信验证码会实时同步并写入 Mac 本地的“信息”数据库文件 `~/Library/Messages/chat.db` 中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：macOS 恶意程序落地并图文引导跳转“完全磁盘访问”设置面板

* **行为序列与强迫交互**：
  1. 尽管上述短信数据在 Mac 本地受到 macOS 透明同意与控制（TCC）机制保护，普通第三方应用无法直接读取 `~/Library/Messages/chat.db`，但若受害者的 Mac 已被诱骗运行窃密木马或伪装工具软件，攻击者便无需触碰受害者手中高度封闭的 iPhone，转而集中诱导用户放开 Mac 端的磁盘访问边界。
  2. 恶意应用在启动后常以“组件初始化异常”“需要扫描系统缓存”“修复驱动兼容性”等温和或阻断式假报错为由，配合图文引导界面甚至自动跳转深链，催促用户打开“系统设置 > 隐私与安全性 > 完全磁盘访问（Full Disk Access）”。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：诱导手动勾选授权或叠加辅助控制完成 TCC 提权

* **行为序列与强迫交互**：
  1. 受害者在系统设置面板中按引导手动开启恶意应用或所属终端/脚本解释器进程的“完全磁盘访问”开关，并输入管理员密码确认授权。
  2. 在更激进的权限诱导变体中，攻击者也可先以较温和借口骗取辅助功能控制权，再结合跨窗操作自动勾选扩权或利用遮罩遮蔽视觉反馈，从而使恶意进程顺利取得覆盖用户主目录受保护文件的完整读取权限。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 4：静默读取 `chat.db` 跨端截获手机 OTP 并协同盗刷账户

* **行为序列与强迫交互**：
  1. 一旦获得“完全磁盘访问”权限，macOS 木马即可直接访问并持续轮询读取 `~/Library/Messages/chat.db`，将原本应仅限手机端查阅的运营商短信动态验证码（OTP）实时外传给攻击者。
  2. 攻击者结合先前在 Mac 浏览器中同步窃取的账户密码、登录会话 Cookie 或自动填充凭据，即可形成“凭据 + 短信二次验证”的完整闭环，在不接触受害者 iPhone 的前提下直接完成网银转账、云服务接管或加密资产账户盗刷。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [iPhone Text Message Forwarding security - Apple Support](https://support.apple.com/guide/security/iphone-text-message-forwarding-security-sec16bb20def/web)
