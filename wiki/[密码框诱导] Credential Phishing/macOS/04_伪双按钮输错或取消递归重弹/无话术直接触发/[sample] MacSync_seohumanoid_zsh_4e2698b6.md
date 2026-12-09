# [sample] MacSync 无文件 zsh 加载器远程管道注入 AppleScript 假密码框与分片外传样本剖析

* **攻击类型**：macOS 密码框诱导 · 终端粘贴 ClickFix 诱饵结合 Base64+Gzip 无文件加载器与远程 AppleScript 假系统密码框窃密
* **活跃时间与地区**：2026 年 11 月 11 日首发捕获 · 面向 macOS 终端/开发者及普通桌面用户群体（本地归档实样，未披露具体受害区域与定量统计）
* **涉事软件与样本**：
  * **载荷文件名**：`seohumanoid_curl_loader.zsh`（本地解包 `.zsh` 脚本，`1,442` 字节）
  * **恶意家族**：`MacSync`（`MacSync Stealer`）
  * **C2 基础设施**：`hxxp://seohumanoid[.]com`（动态脚本拉取接口 `/dynamic?txd=<token>`，附带 `&pwd=$1` 与 32 位 `api-key` 请求头；分片外传接口 `/gate?buildtxd=...`）
  * **本地暂存路径**：`/tmp/osalogging.zip`
  * **样本哈希**：核心脚本 SHA-256 `4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a`
  * **本地样本路径**：`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync_4e2698b617506245_4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zip`；`样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync_4e2698b617506245.zsh`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与引流（终端粘贴命令诱导）

* **行为序列与强迫交互**：
  1. 攻击者面向开发者或普通网页访客构造类似 ClickFix / 软件安装修复引导页面，诱导用户复制恶意终端命令并粘贴到 macOS `Terminal` 中回车执行。
  2. 命令落地或直接执行 `seohumanoid_curl_loader.zsh`（`#!/bin/zsh`，`1,442` 字节）。
* **真实诱骗原话 / 界面文案**：

> **【同家族终端命令安装引导参考文案】**
> * `"Installation via Terminal command"`（通过终端命令安装）
> * `"1. Copy the installation command above."`（1. 复制上方安装命令。）
> * `"2. Open the terminal on your device and paste the command, then press the \"Return\" button."`（2. 打开设备上的终端并粘贴命令，然后按下“Return”键。）
> * `"3. Enter your device password and confirm the installation."`（3. 输入您的设备密码并确认安装。）

![阶段 1 实景（同家族终端诱导序列参照）：网页引导用户复制终端安装命令并粘贴执行，随后触发系统组件修改密码提示框](../../../../assets/samples/macos/ref_lab_jamf_dev_terminal_installer.png)

#### 阶段 2：无文件内存解码与静默远程拉取

* **行为序列与强迫交互**：
  1. 外层 `zsh` 脚本采用单引号 Here-Doc `PAYLOAD_m24301252633240` 封装经 Base64 与 Gzip 二次压缩的载荷，通过 `base64 -D` 与 `gunzip` 管道解码后直接交由 `eval` 在内存中执行，不在磁盘落地二阶段可执行文件。
  2. 解码还原的内层 `daemon_function()` 将标准输入、标准输出与标准错误全部重定向至 `/dev/null` 并后台化，随后携带伪造的 macOS Safari User-Agent 与专属 32 位 `api-key` 请求头访问远端动态接口 `hxxp://seohumanoid[.]com/dynamic?txd=<token>`（若前置步骤已获得口令则附加 `&pwd=$1`）。
  3. 服务端实时下发 AppleScript 文本，外层直接通过标准输入管道送入本机 `osascript` 解释器执行，磁盘全程不落地任何 `.scpt` 文件，静态检查外层脚本无法看到假密码框文案。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段界面话术（后台静默拉取）。

#### 阶段 3：端内强迫交互与递进重弹假密码框

* **行为序列与强迫交互**：
  1. 按 `MacSync` 家族同族远程下发阶段行为，由 `osascript` 渲染或拉起高仿 `System Settings` / `System Preferences` 样式的置顶密码弹窗（或内嵌自绘伪装容器），借系统设置或守护进程权限校验名义索取用户登录/开机密码。
  2. 初次弹窗常刻意保留 `Cancel` 与 `OK` 双按钮以模拟原生 `SecurityAgent` 认证框降低戒心，但点击取消会被脚本循环拦截重弹。
  3. 当用户留空或输入虚假密码时，脚本通过本地口令校验发现错误后，切换为 `Incorrect password. Please try again.` 等递进报错提示迫使受害者交出真实系统口令。
* **真实诱骗原话 / 界面文案**：

> **【同族高仿系统授权与设置弹窗参考文案】**
> * `"System Settings"` / `"System Preferences"`（系统设置 / 系统偏好设置）
> * `"macOS needs your password to continue."`（macOS 需要您的密码才能继续。）
> * `"com.apple.audio.driver2 wants to make changes. Enter your password to allow this."`（com.apple.audio.driver2 想要进行更改。请输入您的密码以允许此操作。）
> * 输错重弹提示：`"Incorrect password. Please try again. (4/10)"`（密码不正确。请重试。(4/10)）

![阶段 3 实景（同序列伪双按钮初态参照）：高仿 macOS 系统授权弹窗，展示锁形图标、用户名预设与 Cancel / OK 双按钮](../../../../assets/samples/macos/ref_lab_objsee_coldroot_daemon_auth.png)

![阶段 3 实景（同序列验密失败递进报错态参照）：高仿 System Preferences 弹窗显示 Incorrect password. Please try again. (4/10) 与蓝色 Continue 按钮](../../../../assets/samples/macos/ref_lab_datadog_syspref_pwd_retry_step2.png)

#### 阶段 4：敏感数据打包、10 MB 分片外传与痕量清除

* **行为序列与强迫交互**：
  1. 获取真实开机密码后，远程下发载荷解锁系统钥匙串并搜集 `login.keychain` 口令、浏览器 Cookie 及加密钱包数据，统一归档至临时路径 `/tmp/osalogging.zip`（与 `MacSync` 同家族链路一致；需说明该步由远端动态接口下发执行，1,442 B 外层壳样本静态未展开内层明文）。
  2. 外层/控制脚本将 `/tmp/osalogging.zip` 按 `10 MB` 切片，循环通过 HTTP `PUT` 请求上传至 C2 `/gate?buildtxd=...` 接口（单片支持最多 8 次指数退避重试）。
  3. 全部切片上传完毕后立即删除 `/tmp/osalogging.zip` 以清除本地作案痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **外层 `zsh` 无文件解码骨架（字节实测原文）**：
  * 脚本长度 `1,442` 字节，全可打印字符，首行声明 `#!/bin/zsh`。
  * Here-Doc 数据块首行 `H4sIAMDq8GoA...` 对应 Gzip 魔数 `1f 8b 08` 的 Base64 编码：
```zsh
#!/bin/zsh
d25349=$(base64 -D <<'PAYLOAD_m24301252633240' | gunzip
H4sIAMDq8GoA...
PAYLOAD_m24301252633240
)
eval "$d25349"
```
* **内层 `daemon_function()` 关键动态交互与外传特征**：
  * **无文件管道注入**：伪造 macOS Safari UA 与 32 位 `api-key` 请求头拉取 `hxxp://seohumanoid[.]com/dynamic?txd=<token>`（及可选 `&pwd=$1`），返回内容直接通过管道喂入 `osascript` 标准输入，避免 `.scpt` 脚本落地。
  * **分片上传与容错**：针对 `/tmp/osalogging.zip` 执行 `10 MB` 分片读取，经 HTTP `PUT` 投递至 `/gate?buildtxd=...`，单片最高重试 8 次（指数退避），完成后立即执行删除清理。
  * **静态边界声明**：外层 `base64 -D | gunzip` 与 `eval` 结构已于本地字节直接核验；动态拉取的远程 AppleScript 假密码框文本取决于服务端实时响应，外层脚本本身不含硬编码弹窗文案。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实样独立逆向档案，暂无外部权威网页报告链接（关联事件档案见同目录 `[事件] Odyssey与MacSync窃密器结合ClickFix与SwiftUI假弹窗接管macOS窃密市场.md`）。
* **真实下载样本**：
  * **来源平台**：本地实测恶意样本归档
  * **完整 SHA-256**：`4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a`
  * **本地样本总库路径**：
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/raw_archives/MacSync_4e2698b61750_4e2698b61750624535ba607d27d1ef1f177057bc13f8901dac4855a84254dd2a.zip`
    * `样本总库_All_Samples/02_密码框诱导_Credential_Phishing/macOS/malicious_samples/payloads/MacSync_4e2698b617506245.zsh`
