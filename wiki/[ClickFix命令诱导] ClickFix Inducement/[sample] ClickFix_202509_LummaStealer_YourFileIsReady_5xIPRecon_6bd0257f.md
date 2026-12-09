# [sample] ClickFix 2025-09 LummaStealer 假下载就绪页与多路出口 IP 探针及只读链接剪贴板劫持实样（6bd0257f）

* **攻击类型**：ClickFix 命令诱导 · 假下载准备页剪贴板覆写与端指纹过滤
* **活跃时间与地区**：首次捕获日期 `2025-09-08`（来源：MalwareBazaar 在野样本）· 原档案未披露具体受害地区、感染规模及涉案金额
* **涉事软件与样本**：伪装通用软件下载打包就绪页面（原始交付文件名 `Your file is ready!.htm`，页面展示诱饵文件名为 `93.121.17.54.zip (43.4 MB)`，占位地址 `hxxps://yourdomain[.]com/setup[.]exe`）；关联恶意家族 `LummaStealer-ClickFix`；引用第三方脚本及资源 `/assets/f.js`、`/service-worker.js`、`code[.]jquery[.]com`；探测接口 `ipv4/ipv6` 多组公网 IP 查询域（`icanhazip[.]com`、`ident[.]me`、`ipecho[.]net`、`tnedi[.]me`、`whatismyip[.]akamai[.]com`、`seeip[.]org`）并回传至 `/submit.php`；SHA-256 `6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a`（文件大小 `16,993` 字节；本地样本总库路径：`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-ClickFix_6bd0257f45b4_6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip`、`样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/LummaStealer-ClickFix_6bd0257f45b4ed35.htm`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：SEO 投毒或恶意下载站引流至假文件准备页

* **行为序列与强迫交互**：
  1. 受害者经下载站或搜索引擎投毒跳转至 `Your file is ready!.htm` 着陆页。
  2. 页面在 `<head>` 声明 `noindex` 标记屏蔽搜索引擎收录，同时展示动态推进的假编译进度条，制造文件正在云端校验打包的紧迫预期。
* **真实诱骗原话 / 界面文案**：

> **【假下载进度条界面文案】**
> * `"Your File is Getting Ready..."`（“您的文件正在准备中……”）
> * `"🛠️ File is being compiled..."`（“🛠️ 文件正在编译打包中……”）
> * `"0%"` -> `"✅ Ready!"`（“0%” -> “✅ 已就绪！”）

#### 阶段 2：客户端环境指纹采集与多路出口 IP 侦察

* **行为序列与强迫交互**：
  1. 页面加载阶段自动运行后台指纹脚本，结合浏览器指纹库、MD5 工作量证明计算与本地 URL 参数向服务端请求解密字符串，用于校验访问者环境。
  2. 在切换至就绪界面后，脚本依次向多组 IPv4 与 IPv6 公网出口查询服务发起探测请求，并将获取到的出口 IP 与客户端指纹提交至同源回传接口，用于过滤安全爬虫及沙箱分析环境。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：只读文本框动态覆写与剪贴板诱导复制

* **行为序列与强迫交互**：
  1. 服务端响应解码后，页面隐藏进度区域并切换为下载就绪界面，同时将只读输入框 `#setupLink` 中的初始占位下载链接动态替换为服务端返回的实际诱导内容。
  2. 页面展示分步操作指南与醒目的压缩包密码提示框，诱导受害者点击「Copy Link」按钮；点击后脚本调用浏览器剪贴板写入接口复制被替换后的内容，并切换按钮文案制造已复制正常链接的假象。
* **真实诱骗原话 / 界面文案**：

> **【伪造下载就绪与剪贴板复制提示文案】**
> * `"Your file is ready!"`（“您的文件已准备就绪！”）
> * `"✔️ Your file is ready and verified"`（“✔️ 您的文件已就绪并通过验证”）
> * `"93.121.17.54.zip (43.4 MB)"`
> * `"📝 Please follow the instructions below:"`（“📝 请按照以下说明操作：”）
> * `"1. Copy the download link below"`（“1. 复制下方的下载链接”）
> * `"2. Paste it into your browser's address bar"`（“2. 将其粘贴至浏览器的地址栏”）
> * `"3. Start downloading the file"`（“3. 开始下载该文件”）
> * `"📋 Copy Link"` -> `"✓ Copied!"`（“📋 复制链接” -> “✓ 已复制！”）
> * `"🔐 Archive password: 2025"`（“🔐 压缩包密码：2025”）

#### 阶段 4：剪贴板载荷执行与窃密木马落地

* **行为序列与强迫交互**：
  1. 按档案归属脉络，受害者在后续运行框/终端或地址栏粘贴并触发执行被动态替换的恶意载荷后，感染 `LummaStealer` 窃密木马，进而导致浏览器凭据、会话 Cookie 与加密资产数据失窃。
  2. 注：本单包实样中最终下发内容依赖服务端响应解密动态注入，静态页面本身未硬编码最终命令字符串。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **页面反收录与伪进度锚定机制**：
  * HTML 头部设置 `<meta name="robots" content="noindex">` 抑制爬虫索引；界面脚本通过随机增量定时器驱动 `#progressFill` 进度条，增强云端编译打包的视觉可信度。
* **工作量证明握手与动态载荷解耦**：
  * 页面内置轻量化 MD5 计算逻辑，对访问令牌与浏览器指纹执行前缀碰撞校验后向根路径发起请求，并对服务端返回的双层编码串解码后动态覆写只读控件 `#setupLink` 的 `value` 属性，使静态文本中仅可见无害占位网址。
* **多端点冗余 IP 探测与高危机制收敛**：
  * 脚本预先对 5 组公网 IP 服务进行 DNS 预解析，并在运行期按序轮询 6 组 IPv4/IPv6 查询域名以规避单一查询服务被代理策略阻断，最终将结果与指纹汇聚至 `/submit.php`；同时加载 `/service-worker.js` 扩展页面控制能力。
  * **防御判定要点**：针对“只读输入框内容被动态篡改 + 异步剪贴板写入 + 多路公网 IP 探测接口集中调用”的组合特征，可在浏览器扩展层与网络出口策略侧同步预警并阻断异常剪贴板写入。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：无（本篇为 MalwareBazaar 在野样本单包实测逆向归档）
* **真实下载样本**：
  * MalwareBazaar 样本检索（SHA-256：`6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a`）：[bazaar.abuse.ch/sample/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a/](https://bazaar.abuse.ch/sample/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a/)
  * 样本总库归档（原始加密归档）：[LummaStealer-ClickFix_6bd0257f45b4_6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/raw_archives/LummaStealer-ClickFix_6bd0257f45b4_6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.zip)
  * 样本总库归档（解包载荷）：[LummaStealer-ClickFix_6bd0257f45b4ed35.htm](file:///C:/my_huawei/端安全检测智能体/样本总库_All_Samples/04_ClickFix命令诱导_ClickFix/Web/malicious_samples/payloads/LummaStealer-ClickFix_6bd0257f45b4ed35.htm)
  * 调研语料本地路径：[6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.htm](file:///C:/my_huawei/端安全检测智能体/诱骗类调研wiki/corpus/samples/unpacked/6bd0257f45b4ed35/6bd0257f45b4ed35455ccbb648bc727ac6bb0dbe5ca043ef85924e4ee466a12a.htm)
