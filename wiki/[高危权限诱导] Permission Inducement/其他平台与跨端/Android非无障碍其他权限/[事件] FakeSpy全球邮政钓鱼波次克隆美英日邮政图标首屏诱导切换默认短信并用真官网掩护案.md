# [事件] FakeSpy全球邮政钓鱼波次克隆美英日邮政图标首屏诱导切换默认短信并用真官网掩护案

* **攻击类型**：高危权限诱导 · 短信钓鱼（Smishing）+ 仿冒全球邮政应用 + 首屏诱导接管默认短信应用（`Change SMS App`）与忽略电池优化 + 真官网 WebView 掩护
* **活跃时间与地区**：2017 年 10 月首次发现、2018 年 10 月再度报告、2020 年 4 月至 7 月新一轮全球化扩散 · 早期针对韩国与日本，后续扩展至中国大陆、中国台湾、法国、瑞士、德国、英国、美国
* **涉事软件与样本**：
  * **关联威胁组织**：**Roaming Mantis**（ローミングマンティス，中国语系威胁行为体）
  * **恶意家族**：**FakeSpy**（MITRE ATT&CK 软件编号：`S0509`）
  * **冒充品牌与机构**：美国邮政（United States Postal Service / USPS）、英国皇家邮政（Royal Mail）、德国邮政（Deutsche Post / DHL Group）、法国邮政（La Poste）、日本邮政（日本郵便）、雅玛多运输（ヤマト運輸）、中华邮政（中華郵政）、瑞士邮政（Swiss Post），以及早期 JPCERT 报告中冒充的佐川急便
  * **已知包名与文件**：`da.hao.pao.bin`（中华邮政仿冒样本）；内置动态库 `libmsy.so`、加密资产 `assets/tong.luo` 与解密载荷 `mycode.jar`
  * **C2 基础设施**：使用 `.club` 顶级域名且全部注册于中国互联网应用服务商 `Bizcn, Inc` 的 `"Li Jun Biao"` 名下；通信端点包括 `/servlet/ContactUpload`、`/servlet/xx`、`/servlet/SendMassage2`、`/servlet/AppInfos`
  * **高危权限**：`READ_PHONE_STATE`、`READ_SMS`、`RECEIVE_SMS`、`WRITE_SMS`、`SEND_SMS`、`INTERNET`、`WRITE_EXTERNAL_STORAGE`、`READ_EXTERNAL_STORAGE`、`RECEIVE_BOOT_COMPLETED`、`GET_TASKS`、`SYSTEM_ALERT_WINDOW`、`WAKE_LOCK`、`ACCESS_NETWORK_STATE`、`REQUEST_IGNORE_BATTERY_OPTIMIZATIONS`、`READ_CONTACTS`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒各国邮政群发 Smishing 钓鱼短信引流

* **行为序列与强迫交互**：
  1. 攻击者通过短信钓鱼（Smishing）向目标手机发送伪装成当地邮政或物流公司的通知短信。例如在早期 JPCERT 披露的案例中，冒充**佐川急便**发送包含「通知」字样的短信；2020 年波次则大范围冒充 USPS、Royal Mail、La Poste、日本郵便、中華郵政等官方快递通知。
  2. 受害者点击短信中的恶意链接后，被跳转至仿冒当地邮政服务的钓鱼网页，页面提示用户下载并安装对应的「邮政官方 Android 应用」（实际为 FakeSpy APK）。
* **真实诱骗原话 / 界面文案**：

> **【钓鱼短信主题标签】**
> * 「通知」（佐川急便仿冒短信中的告知标题，源自 JPCERT 披露案例）
>
> **【原文转述话术】**
> * 冒充各地邮政局或快递公司向被害者发送伪造短信，诱导点击其中链接访问钓鱼网页，并提示下载安装对应邮政/运输服务应用。

#### 阶段 2：引导开启未知来源并批量索取 15 项高危权限

* **行为序列与强迫交互**：
  1. 用户点击下载并触发 APK 安装时，系统引导用户进入 `[設定] -> [セキュリティ] -> [不明なリソース]`（设置 -> 安全 -> 未知来源）授权允许安装来自未知来源的应用。
  2. 随后 `PackageInstaller` 界面向用户列出包括读取/接收/写入/发送短信、读取联系人、悬浮窗（`SYSTEM_ALERT_WINDOW`）、开机自启（`RECEIVE_BOOT_COMPLETED`）、忽略电池优化及外部存储读写在内的 15 项权限，诱使用户点击确认完成安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体诱骗话术。

#### 阶段 3：首屏连弹默认短信与电池白名单框，随即跳转真官网掩护

* **行为序列与强迫交互**：
  1. 应用安装完成并首次打开后，屏幕连续弹出两个关键系统授权弹窗：
     * **更改默认短信应用弹窗（`Change SMS App`）**：诱骗用户将伪造的邮政应用设为默认短信处理程序，使其获得拦截设备全部来信 SMS 并向 C2 复制外传的权限；
     * **忽略电池优化弹窗（`Ignore Battery Optimization`）**：诱导将应用加入白名单，确保即使手机熄屏或锁屏时恶意进程仍能全功率驻留运行。
  2. 为维持正规应用的假象、消除用户疑虑，FakeSpy 使用与官方一致的应用图标与 UI 外观，并在应用启动后通过 `WebView` 直接将用户重定向并渲染对应国家邮政局的**真实官方网站页面**。
  3. 若在实体手机上再次点击打开该应用，FakeSpy 会跳转至系统应用设置页（而若检测到运行在模拟器中，则弹出 Toast 提示并自删除且隐藏图标）。
* **真实诱骗原话 / 界面文案**：

> **【系统弹窗触发提示与模拟器自毁文案】**
> * `"Change SMS App"`（更改默认短信应用弹窗）
> * `"Ignore Battery Optimization"`（忽略电池优化弹窗）
> * `"インストールが完了しました"`（直译：「安装已完成」——仅在检测到模拟器环境时弹出的 Toast 提示，随后自动删除自身）

#### 阶段 4：动态解密 DEX 窃取金融/短信/通讯录并蠕虫式扩散

* **行为序列与强迫交互**：
  1. 安装并获权后，恶意样本（如中华邮政仿冒包 `da.hao.pao.bin`）调用原生库 `libmsy.so` 解密 `assets` 目录下的加密文件 `tong.luo` 得到 `mycode.jar`，并将其动态加载至 FakeSpy 进程中执行。
  2. 木马收集设备电话号码、型号、系统版本、电信运营商 IMSI、IMEI、已安装应用列表，专项检查是否安装银行或加密货币交易应用以及 `NPKI`（国家公钥基础设施）目录下是否存有金融交易数字证书，并窃取全部联系人与收到的 SMS 短信内容及发件人信息上传至 C2。
  3. 调用 `sendAll` 函数向感染设备通讯录中的**全部联系人**自动群发附带 FakeSpy 下载页面链接的钓鱼短信，形成蠕虫式传播循环。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **动态加载与资源隐匿**：APK 内置加密资产 `assets/tong.luo`，通过原生库 `libmsy.so` 运行时解密为与原资产大小几乎完全一致的压缩包 `mycode.jar`，随后由进程动态加载执行真实窃密逻辑（可通过 `adb logcat` 观测加载日志）。
* **多进程 `ptrace` 反调试与反模拟器检测**：
  * 创建子进程并利用多进程 `ptrace` 机制实施反调试保护；
  * `onStart` 函数检测设备特征中的 `"Emulator"` 字符串及 `x86` 处理器型号；`getMachine` 函数通过 `TelephonyManager` 检查 `deviceID`、电话号码（如模拟器默认号段与端口 `5554`）、`IMEI` 与 `IMSI`。若判定为模拟器，提示 `"インストールが完了しました"` 后自删除并隐藏图标。
* **核心窃密与传播函数映射**：
  * `upCon`：遍历读取通讯录（`Mobile`、`Contacts`、`Name`），POST 上传至 `/servlet/ContactUpload`；
  * `onStartCommand`：采集 `Mobile`、`Machine`、`Sversion`、`Bank`（银行/加密货币应用探测）、`Provider`（IMSI）、`npki`（金融证书目录检查），上传至 `/servlet/xx`；
  * `onReceive`：作为默认短信应用拦截来信 SMS 的 `Mobile`、`Content`、`Sender`、`Time`，上传至 `/servlet/SendMassage2`；
  * `sendAll`：向通讯录全部联系人自动下发含恶意安装页链接的 Smishing 短信；
  * `upAppinfos`：采集 `IMEI` 与全部已安装应用清单，上传至 `/servlet/AppInfos`；
  * `isNetworkAvailable`：检测网络与 Wi-Fi 状态，代码中残留中文字符串常量 `"===状态==="` 与 `"===类型==="`。
* **C2 加密与归因痕迹**：新版样本的 `main` 函数调用 `jUtils.decrypt()` 使用 DES 算法及硬编码明文密钥 `"TEST"` 对十六进制编码的 C2 URL 进行解密；C2 域名均采用 `.club` 顶级域，注册于中国 `Bizcn, Inc` 的 `"Li Jun Biao"` 名下，且部分 APK 应用包名采用中文普通话拼音（如歌曲歌词、食物、地名）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [世界中の郵便サービスアプリを偽装するFakeSpy](https://www.cybereason.co.jp/blog/security_information_explanation/cyberattack/5039)
  * [FakeSpy Software S0509 Technical Profile](https://attack.mitre.org/software/S0509)
