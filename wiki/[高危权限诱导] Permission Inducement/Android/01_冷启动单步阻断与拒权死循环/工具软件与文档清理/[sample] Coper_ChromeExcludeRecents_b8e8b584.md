# [sample] Coper 家族 `com.upon.front` 仿冒 Chrome `excludeFromRecents` 隐身与动态解密诱导样本（`b8e8b584`）

* **攻击类型**：高危权限诱导 / Android 银行木马投递壳与动态无障碍诱导（仿冒 Google Chrome 浏览器、加密资产运行期解密推送无障碍指引与拒权循环重拉）
* **活跃时间与地区**：2025 年收录于 MalwareBazaar（本地实测在野样本）· 实拍界面同时使用英文与土耳其语诱导文案；具体国家发案量与涉案金额未披露
* **涉事软件与样本**：
  * **伪装应用**：`Chrome`（仿冒 Google Chrome 浏览器）
  * **包名与文件体积**：`com.upon.front`（`2,774,577` 字节）
  * **签名证书**：`META-INF/TESTKEY.RSA`
  * **恶意家族**：`Coper`
  * **核心载荷与加密资产**：单 `classes.dex` + 4 种 ABI 原生库 `libvixt.so` + 加密 JS 资产 `assets/BhF39pvP.js`（需运行期解密口令）
  * **动态观测权限与诱导目标**：电话权限（`make and manage phone calls`）、短信权限（`send and view SMS messages`）、系统无障碍服务（`Chrome`）
  * **SHA-256 哈希**：`b8e8b584f5de2f13818e7068fb5e2063c18c644667a9909d79bb7ddec76a0468`
  * **本地样本总库路径**：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_b8e8b584f5de2f13.apk`

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：仿冒 Chrome 安装与静态壳层隐蔽

* **行为序列与强迫交互**：
  1. 攻击者将样本桌面名称设为「`Chrome`」，包名伪装为 `com.upon.front`，诱导受害者将其视为 Google Chrome 浏览器安装。
  2. APK 在明文外壳中不直接暴露完整无障碍配置与诱导逻辑（静态清单未见 `BIND_ACCESSIBILITY_SERVICE` 声明，资源表被裁剪，真实 JS 载荷加密藏于 `assets/BhF39pvP.js` 并配合 `libvixt.so` 原生库），同时启动 Activity 设置 `excludeFromRecents=true` 以隐藏最近任务栏痕迹。
* **真实诱骗原话 / 界面文案**：原文未披露安装前分发页的具体话术，桌面图标及服务名称均伪装为「`Chrome`」。

#### 阶段 2：冷启动连续弹窗索要通话与短信高危权限

* **行为序列与强迫交互**：
  1. 应用启动后（真机 UTG 实测 Step 1–2 `GrantPermissionsActivity`），立即以「`Chrome`」名义连续弹出 Android 系统权限请求框，先后索取拨打与管理电话权限、发送与查看短信权限。
  2. 测试中连续点击「`Deny`」拒绝上述两项权限后，应用仍继续推进后续流程，并在系统顶部通知栏持续常驻一条无法轻易忽略的土耳其语引导通知横幅。
* **真实诱骗原话 / 界面文案**：

> **【运行期系统权限弹窗与常驻通知文案（本机真机 UTG 实拍原文）】**
> * 通话权限弹窗：`"Allow Chrome to make and manage phone calls?"`（允许 Chrome 拨打和管理电话吗？），按钮 `"Allow"` / `"Deny"`
> * 短信权限弹窗：`"Allow Chrome to send and view SMS messages?"`（允许 Chrome 发送和查看短信吗？），按钮 `"Allow"` / `"Deny"`
> * 顶部常驻通知横幅（土耳其语）：`"Servisileri etkinleştirin"` / `"Chrome"`（请启用服务 / Chrome，存在土耳其语拼写错误 `Servisileri`）

![阶段 2 实景（本机实拍）：`Coper` `b8e8b584` 真机单帧实拍画面，展示应用以 `Chrome` 名义弹出 `"Allow Chrome to make and manage phone calls?"` 系统权限请求框](../../../../assets/samples/android/b8e8b584f5de_raw_frame.png)

#### 阶段 3：动态解密推送仿冒引导页、跳转系统无障碍与拒权循环重拉

* **行为序列与强迫交互**：
  1. 拒权返回桌面后（UTG Step 3–4），动态解密后的载荷拉起伪装引导页 `p041j`，页面中央显示「`Enable Accessibility Service`」操作指南，明确要求用户找到「`Chrome`」并打开开关，下方提供蓝色「`Open Settings`」按钮及土耳其语底部提示。
  2. 用户点击「`Open Settings`」后被直接跳转至 Android 系统「无障碍」列表页（UTG Step 5–8），列表中显示已下载应用「`Chrome`（`Off`）」；进入详情页可见「`Use Chrome`」、「`Chrome shortcut`」以及土耳其语服务说明「`Erişilebilirlik Servisileri Etkinleştirme`」。
  3. 当测试未在系统设置中开启开关并尝试返回时，恶意程序在约 `2.0` 秒后自动重新弹出同一份 `p041j` 无障碍诱导页，形成拒权死循环；在拒绝后 `10.5` 秒时，再次重新弹出「`Allow Chrome to make and manage phone calls?`」权限框循环逼迫授权。
* **真实诱骗原话 / 界面文案**：

> **【端内仿冒无障碍引导页 `p041j` 与系统无障碍详情页文案（本机真机 UTG 实拍原文）】**
> * 引导页主标题：`"Enable Accessibility Service"`（启用无障碍服务）
> * 分步操作指示：`• Find 'Chrome'`（找到 ‘Chrome’）、`• Set switch ON`（将开关设为开启）
> * 跳转按钮与底部提示：`"Open Settings"`（打开设置）、`"Lütfen Chrome ayarını etkinleştirin"`（请启用 Chrome 设置）
> * 无障碍详情页内服务描述（土耳其语）：`"Erişilebilirlik Servisileri Etkinleştirme"`（启用无障碍服务）

![阶段 3 实景（本机实拍）：`Coper` `b8e8b584` 真机 UTG 11 帧完整流转实景，完整记录通话/短信权限弹窗、常驻土耳其语通知、`p041j` 无障碍引导页、系统无障碍列表与详情页以及拒权后 `2.0s` / `10.5s` 自动重拉死循环](../../../../assets/samples/android/b8e8b584f5de_utg_storyboard.png)

---

### 真实样本静态逆向与代码对抗特征

* **静态壳层与加密资产对抗**：APK 共含 63 个条目，表面仅有单个 `classes.dex`，但随包携带 4 种 CPU 架构的原生库 `libvixt.so` 以及加密脚本资产 `assets/BhF39pvP.js`（静态读取提示加密需要口令）。
* **静态清单零声明与运行期动态加载**：由于核心引导逻辑封装在加密载荷中，静态权限扫描未直接命中 `BIND_ACCESSIBILITY_SERVICE` 或 `AccessibilityService` 声明，表现为静态投递壳形态；但真机运行期解密后即可推送 `p041j` 无障碍引导界面与通知栏诱导。
* **伪装与隐藏配置**：启动入口配置 `excludeFromRecents=true` 隐藏最近任务列表；桌面应用名与无障碍列表服务名共用标签资源 `@7F030001`（值为 `Chrome`），无障碍服务说明缺失常规用途解释（或以拼写异常的土耳其语字符串填充）；签名证书为测试证书 `META-INF/TESTKEY.RSA`。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * 本篇为本地实测在野样本（源自 MalwareBazaar_2022_2026 样本池）的真机 UTG 与静态取证个案剖析，未单独绑定外部网页报道 URL。
* **真实下载样本**：
  * SHA-256：`b8e8b584f5de2f13818e7068fb5e2063c18c644667a9909d79bb7ddec76a0468`
  * 本地归档路径：`样本总库_All_Samples/01_高危权限诱导_Permission_Inducement/Android/malicious_samples/payloads/Coper_b8e8b584f5de2f13.apk`
