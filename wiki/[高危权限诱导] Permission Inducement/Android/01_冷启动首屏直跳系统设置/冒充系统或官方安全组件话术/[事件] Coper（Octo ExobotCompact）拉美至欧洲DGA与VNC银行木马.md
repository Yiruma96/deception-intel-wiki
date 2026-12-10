# [事件] Coper（Octo ExobotCompact）拉美至欧洲DGA与VNC银行木马

* **攻击类型**：Android 银行木马（MaaS 恶意软件即服务）· 两阶段释放器（Zombinder）绕过 Android 13+ 受限设置 + 仿冒商店/VPN/浏览器诱开无障碍服务 + 覆盖层窃密（Injects）、键盘记录、短信拦截与黑屏 VNC 设备接管（ODF）
* **活跃时间与地区**：2016（Exobot 起源）→ 2019（ExobotCompact）→ 2021-07（Coper 哥伦比亚首现）→ 2022（Octo 品牌重塑）→ 2024-02/03（Team Cymru 监测期）→ 2024-09（Octo2 欧洲现身并持续至 2025）· 哥伦比亚、葡萄牙、西班牙、土耳其、美国、意大利、波兰、摩尔多瓦、匈牙利（历史变体亦波及加拿大、中东、新加坡与澳大利亚；CIS 国家、中国 `cn` 与乌克兰 `ua` 在注册过滤中被硬编码排除）· 定量规模：Team Cymru 监测全网活跃 Coper/Octo C2 服务器合计接入近 `45,000` 台受控设备，累计拦截近 `700,000` 条短信；其中单个控制器 `91.240.118.224` 即连接 `486` 台设备（约 80% 位于土耳其），且自 2024 年 1 月中旬起发现 `84` 个共享同类 X.509 证书主题的服务器 IP
* **涉事软件与样本**：
  * **伪装应用与释放载体**：Bancolombia `"Personas"`、Facebook、`Google Chrome`、Poker 应用、`NordVPN`、`Enterprise Europe Network`（`Europe Enterprise`）、`Google Play`；第一阶段释放器 `Zombinder`
  * **恶意家族与开发者**：`Exobot` → `ExobotCompact` / `Coper` / `Octo`（地下论坛昵称 `"Architect"`）→ `Octo2`（2024 年源码泄露后原作者发布的新变体）
  * **公开报告样本哈希与包名（ThreatFabric `Octo2` IOCs）**：
    * `83eea636c3f04ff1b46963680eb4bac7177e77bbc40b0d3426f5cf66a0c647ae`（`NordVPN` / `com.handedfastee5`）
    * `6cd0fbfb088a95b239e42d139e27354abeb08c6788b6083962943522a870cb98`（`Europe Enterprise` / `com.xsusb_restore3`）
    * `117aa133d19ea84a4de87128f16384ae0477f3ee9dd3e43037e102d7039c79d9`（`Google Chrome` / `com.havirtual06numberresources`）
  * **C2 与基础设施 IOCs（Team Cymru）**：IP `94.156.68.191`、`91.240.118.224`（X.509 证书主题 `CN=www.example.com,OU=Department,O=Company`）；C2 URL：`https://karmelinanoonethousandbaby[.]net/YzI4MGFhZjI2MmM5/`、`https://185.198.69[.]111/NTBiZmM4ZDQ2MWY2/`、`https://2.57.149[.]150/ZTIwNDEzZjM4YjYw/`、`https://2istanbullu2586[.]xyz/ZTIwNDEzZjM4YjYw/`、`https://83.97.73[.]195/MzZhMGJjZTJkOGI3/`、`https://o3c31x4fqdw2[.]lt/MTU2OWE0NzJjNGY5/`、`https://0n75w55jyk66[.]pw/MTU2OWE0NzJjNGY5/`、`https://91.240.118[.]224/NjQyNDcyMjE3ZWU3/`、`https://sanagerekkalmaz1453[.]shop/MTFiMzQ4NGQ2MWU4/`、`https://185.122.204[.]122/MDViMDU3NDYwMTBm/`
  * **本地归档实样**：`Octo_45dbfe5c6e12786e.apk`（原始文件名 `GooglePlay.apk`，包名 `com.gavetopydw`，显示名 `Google Play`，签名 `android@android.com` 测试钥，SHA-256 `45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413`，样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_45dbfe5c6e12_45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip` 与 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_45dbfe5c6e12786e.apk`）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：接触与仿冒分发

* **行为序列与强迫交互**：
  1. `Coper / Octo` 作为 MaaS 运营服务向客户开放管理面板（Panel）与生成器（Builder），客户按目标国家/语种定制伪装应用：2021 年在哥伦比亚伪装为 Bancolombia 的 `"Personas"` 应用；后续波次与 2024 年 9 月现身的 `Octo2` 则在欧洲（意大利、波兰、摩尔多瓦、匈牙利）及全球仿冒 `Google Chrome`、`NordVPN`、`"Enterprise Europe Network"`（`Europe Enterprise`）、`Facebook`、Poker 应用及 `Google Play` 等高信任度软件分发安装。
  2. 在 `Octo2` 欧洲战役中，攻击者采用 `Zombinder` 作为第一阶段安装释放器（Dropper）：受害者侧载并启动第一阶段外壳后，应用弹出引导请求安装一个额外 `"plugin"`（实为 `Octo2` 主体 APK），借由分步安装绕过 Android 13+ 对侧载应用开启敏感权限的受限设置（Restricted Settings）防护。
* **真实诱骗原话 / 界面文案**：

> **【Zombinder 第一阶段释放器诱导安装组件原话】**
> * `"plugin"`（在 `Zombinder` 启动后向受害者请求安装额外「插件」，实际投递 `Octo2` 主体）
>
> **【原文转述话术】**
> * 攻击者通过 MaaS 构建器将木马伪装为特定地区的银行应用（如哥伦比亚 Bancolombia `"Personas"`）或通用高信任工具（`Google Chrome`、`NordVPN`、`Enterprise Europe Network`、`Facebook`、`Google Play`）诱使受害者侧载；`Zombinder` 启动后则以需要安装附加 `"plugin"` 为由引导用户放行二阶段安装。

#### 阶段 2：设备注册、地域过滤与后台保活授权

* **行为序列与强迫交互**：
  1. 样本安装启动后，向 C2 服务器发起设备注册（`bR`），采集并上传 IMEI（`tA`）、手机号（`tB`）、设备国家（`tC`）、系统语言（`tD`）、Android 版本（`tE`）、设备型号（`tF`）、运营商（`tG`）及真实 IP（`rIP`，查询 `ip-api.com/json`）。
  2. 服务端脚本校验 `$country` 与 `$lang` 字段以及模拟器/虚拟机环境：若设备位于独联体（CIS：亚美尼亚、阿塞拜疆、白俄罗斯、哈萨克斯坦、吉尔吉斯斯坦、摩尔多瓦、俄罗斯、塔吉克斯坦、土库曼斯坦、乌兹别克斯坦）或使用其官方语言，以及中国（`cn`）与乌克兰（`ua`），均会在注册阶段被拒绝感染。
  3. 同时，木马在端侧请求后台运行与数据使用权限（如 Manifest 中的 `REQUEST_COMPANION_RUN_IN_BACKGROUND` / `REQUEST_COMPANION_USE_DATA_IN_BACKGROUND` 以及本地实样运行期弹出的 `Let app always run in background?` 系统弹窗）以确保持久驻留。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍仿 Google Play 样本 `45dbfe5c6e12` 后台运行索权弹窗原话】**
> * `"Let app always run in background?"` / `"Allowing Google Play to always run in the background may reduce battery life."`（是否允许应用始终在后台运行？/ 允许 Google Play 始终在后台运行可能会缩短电池续航。）

#### 阶段 3：端内无障碍诱导（Accessibility Index）与防卸载锁定

* **行为序列与强迫交互**：
  1. 注册成功后，C2 下发配置与默认内置的 `Accessibility Index` 诱导页（归属 `specials` 类别，安装即自带且不可移除），通过社工页面与顶部通知横幅向受害者展示开启无障碍服务的指引。
  2. 在本地实样 `45dbfe5c6e12`（`GooglePlay.apk`，`com.gavetopydw`）中，应用顶部弹出 `"Enable service / Google Play"` 通知，并在 ARSC 资源中嵌入安全恐吓引导文案 `"Enable this service to protect you..."`（启用此服务以保护您/您的设备），诱导用户在系统无障碍列表中打开伪装为 `Google Play` 的无障碍开关。
  3. 获取无障碍权限与设备管理器权限（`BIND_DEVICE_ADMIN`）后，木马借助 `iAc=1` 与 `dA` 状态向 C2 上报，并在端侧利用 `block_push_apps` 屏蔽目标银行与安全应用的推送通知，以及通过 `uninstall_apps` 与 `uninstall_delay` 按预定延迟卸载指定应用或阻止自身被移除。
* **真实诱骗原话 / 界面文案**：

> **【本机实拍与 ARSC 提取原话（`45dbfe5c6e12` 仿 Google Play 实样）】**
> * `"Enable service"` / `"Google Play"`（启用服务 / Google Play）
> * `"Enable this service to protect you..."`（启用此服务以保护您……）

![阶段 3 实景（本机实拍）：Octo 实样 45dbfe5c6e12 仿冒 Google Play 推送启用服务通知并弹出后台常驻授权弹窗](../../../../assets/samples/android/45dbfe5c6e12_emu_step1.png)

#### 阶段 4：覆盖层窃密、按键记录、短信截留与黑屏 VNC 欺诈

* **行为序列与强迫交互**：
  1. **动态覆盖层窃密（Injects）**：当受害者打开 `desired_apps` 指定的目标应用时，木马依据 `injects_list` 触发 HTML/URL 覆盖层（含默认 `specials` 内置的 `gmail`、`pattern`、`pin` 等模板），利用 `onblur` 事件捕获输入内容，并将设备与目标应用真实信息回填页面提升逼真度（例如 `Gmail Fake` 会预填用户邮箱地址仅要求输入密码），从而窃取账号密码、Cookie、锁屏图案（Fake Pattern）及 PIN 码。
  2. **全局键盘记录（Keylogger）**：当 `keylogger_enabled=1` 时，木马记录所有键盘输入、点击事件、应用密码、图形解锁图案、PIN、推送通知及浏览器数据，暂存于应用数据目录并在读取回传后立即删除本地记录文件以抹除痕迹。
  3. **短信拦截与传播（SMS Interception）**：取得短信权限后，通过 `EXC_SMSRCV` 中止 `SMSReceived` 广播使受害者无法收到新短信提醒，同时提取发件人（`sA`）、正文（`sB`）与时间戳（`sT`）回传 C2；亦可调用 `sms` 指令从受感染手机向指定号码发送短信扩散钓鱼链接。
  4. **黑屏 VNC 远程设备接管（ODF）**：运营商通过 `vnc_start`、`set_vnc_task`、`vncScr` 等指令开启 VNC 远控，可开关设备提示音、启用虚拟键盘、发送解锁图案、执行远控手势并调节屏幕背光（Modifying the device backlight），在屏幕看似处于休眠/黑屏状态时直接从受害者本机发起银行转账。在 `Octo2` 中，新增 `"SHIT_QUALITY"` 模式将截图转为半字节灰度低质量 JPEG 以在弱网下维持远控低延迟与稳定性。

![阶段 4 实景（报告原图）：Coper/Octo 默认内置 specials 覆盖层模板表（gmail、pattern、pin）](../../../../assets/report_screenshots/p1_perm/www-team-cymru-com-dddf7d2585_aa721b38.png)

![阶段 4 实景（报告原图）：Coper/Octo 远控参数与设备状态上报字段映射表（含 iAc 无障碍、vncScr 截屏、sA/sB 短信等）](../../../../assets/report_screenshots/p1_perm/www-team-cymru-com-dddf7d2585_3d72e134.png)

* **真实诱骗原话 / 界面文案**：原文未披露覆盖层内具体钓鱼文案（`Gmail Fake` 通过预填受害者邮箱的仿冒登录表单要求输入密码，`Fake Pattern` 与 `pin` 展示仿冒系统锁屏图案与 PIN 验证界面）。

---

### 真实样本静态逆向与代码对抗特征

* **配置字段、C2 指令与协议加解密机制（Team Cymru & ThreatFabric）**：
  * **核心配置参数**：`block_push_apps`（屏蔽指定应用推送）、`desired_apps`（目标应用列表）、`domains_bot` / `extra_domains`（主备 C2）、`keylogger_enabled`、`injects_list` / `injects_to_disable`、`net_delay`、`smarts_ver`、`uninstall_apps` / `uninstall_delay`。
  * **远控指令集**：`delete_bot`、`intercept_off / _on`、`lock_off / _on`、`open_url`、`set_vnc_task`、`sms`、`start_ / stop_keylogger`、`vnc_start / _stop`。
  * **字符串与载荷加密演进**：早期 `Coper/Octo` 使用硬编码 RC4 密钥 `lU0jgv9f6hgMZI48x` 加密 DEX 类字符串，C2 通信采用 AES 加密后 Base64 编码；2024 年 9 月的 `Octo2` 进一步升级为多阶段解密并动态加载额外原生库，由原生库负责解密主体载荷、按每次请求附带 `"Salt"` 动态派生通信密钥，并启用基于日期的专有域名生成算法（DGA）动态生成 C2 域名。部分样本在 `lB` 标签字段出现 `'apkcrypt'` 特征，表明其借助第三方加密壳服务打包。
* **本地归档实样 `Octo_45dbfe5c6e12786e.apk`（SHA-256：`45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413`）静态逆向实证**：
  * **基础元数据**：体积 `540,229` 字节，原始文件名 `GooglePlay.apk`，包名 `com.gavetopydw`，签名为泄露的 AOSP 测试证书（`android@android.com`）。
  * **Manifest 权限与组件**：共声明 30 项权限，明文命中 `AccessibilityService`、`BIND_ACCESSIBILITY_SERVICE`、`BIND_DEVICE_ADMIN`、`BIND_NOTIFICATION_LISTENER_SERVICE`、`READ_SMS`、`RECEIVE_SMS`、`SEND_SMS`、`WRITE_SETTINGS`。
  * **ARSC 混淆键诱导取证**：在 `resources.arsc` 资源表中通过混淆键名 `QCwVHtBxWoPvmg` 存储诱导字符串 `"Enable this service to protect you..."`，键 `a` 映射为 `"Google Play"`；静态 DEX 仅含 1 个体积 `6,224` 字节的轻量化加载壳（无商业加壳器命中）。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Coper / Octo: A Conductor for Mobile Mayhem with Eight Limbs - Team Cymru](https://www.team-cymru.com/post/coper-octo-a-conductor-for-mobile-mayhem-with-eight-limbs)
  * [Octo2: European Banks Already Under Attack by New Malware Variant - ThreatFabric](https://www.threatfabric.com/blogs/octo2-european-banks-already-under-attack-by-new-malware-variant)
* **真实下载样本**：
  * `Octo_45dbfe5c6e12786e.apk`（`Octo`）：SHA-256 `45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413` | 本地样本总库路径 `样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/raw_archives/Octo_45dbfe5c6e12_45dbfe5c6e12786ec990276f88c3650c2aaa7776a2304813397f193660365413.zip`、`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Octo_45dbfe5c6e12786e.apk`
