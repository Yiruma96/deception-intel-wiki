# [事件] ESET揭露假冒Flash Player安卓银行木马横扫澳新土美逾15家主流银行并借设备管理员权限阻断常规卸载案

* **攻击类型**：Android 银行木马 · 虚假插件伪装 + 覆盖层钓鱼窃密 + 短信 2FA 拦截与设备管理员防卸载
* **活跃时间与地区**：2016 年初注册域名并开展攻击（2016 年 3 月披露） · 横跨澳大利亚、新西兰、土耳其与美国，定向攻击约 20 家主流银行移动客户端（C2 下发目标清单共包含 49 个应用）
* **涉事软件与样本**：
  * **恶意家族**：`Android/Spy.Agent.SI`
  * **伪装载体**：冒充 `Flash Player`（使用仿真图标，请求管理员权限后隐藏桌面图标）
  * **目标银行应用（原文列举 20 家，另覆盖 Google 账号）**：
    * 澳大利亚：Westpac、Bendigo Bank、Commonwealth Bank、St. George Bank、National Australia Bank (NAB)、Bankwest、Me Bank、ANZ Bank
    * 新西兰：ASB Bank、Bank of New Zealand (BNZ)、Kiwibank
    * 美国：Wells Fargo
    * 土耳其：Halkbank、Yapı Kredi Bank、VakıfBank、Garanti Bank、Akbank、Finansbank、Türkiye İş Bankası、Ziraat Bankası
  * **高危权限**：设备管理员权限（Device Administrator）、短信拦截与删除、悬浮窗覆盖（Overlay Activity）

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：动态变换 URL 路径的假冒 Flash Player 分发

* **行为序列与强迫交互**：
  1. 攻击者在当年早些时候注册的多个恶意域名上托管伪装为 `Flash Player` 的恶意 APK（带有仿真度极高的图标）。
  2. 为规避安全产品的 URL 拦截检测，服务器每小时自动重新生成一次恶意 APK 的下载路径，诱导受害者下载安装。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 2：诱导激活设备管理员并隐藏图标收集设备画像

* **行为序列与强迫交互**：
  1. 应用安装并启动后，立即向用户请求激活系统设备管理员（Device Administrator）权限。
  2. 随后木马隐藏 `Flash Player` 桌面图标并在后台持续潜伏运行，向 C2 服务器回传设备型号、IMEI、系统语言、SDK 版本以及设备管理员是否已激活的状态。
  3. 木马扫描并上报本机已安装的应用列表（含银行客户端），接收 C2 下发的 49 个目标应用清单。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：命中银行包名投射高仿登录覆盖层窃密

* **行为序列与强迫交互**：
  1. 当受害者启动目标列表中命中银行的官方移动客户端（或 Google 账号界面）时，木马立即在真应用顶部弹出高仿虚假登录窗口。
  2. 受害者在毫不知情的情况下输入网银用户名、客户号与密码后，窗口即关闭；所填数据不经本地校验，立即以明文形式直接发往远端服务器（尽管常规设备与服务器通信本身加密）。
* **真实诱骗原话 / 界面文案**：

> **【高仿银行覆盖层界面原文（据报告实景图）】**
> * 仿冒 Commonwealth Bank：`Client number`（客户编号） / `Password`（密码） / `Log on`（登录）
> * 仿冒 Wells Fargo：`Username (Online Username)`（用户名） / `Password (Online Password)`（密码） / `Sign On`（登录）
> * 仿冒 NAB：`NAB ID` / `Password`（密码） / `Login`（登录）

![阶段 3 实景（报告原图）：Android/Spy.Agent.SI 针对 Commonwealth Bank、Wells Fargo 与 NAB 的高仿登录覆盖层截图](../../../../assets/report_screenshots/p1_perm/www-securityweek-com-1dde17d446_f7b99d7c.png)

#### 阶段 4：静默劫持短信验证码与覆盖层锁死防卸载

* **行为序列与强迫交互**：
  1. 木马拦截设备接收到的所有短信，将来自银行的短信验证码立即转发给攻击者并从受害者手机本地删除，在不引发用户察觉的前提下绕过基于短信的双因素认证（2FA）。
  2. 常规情况下卸载木马须先在 `Settings > Security > Device administrators > Flash Player` 取消勾选再卸载；但攻击者可下发指令阻断取消激活操作：一旦用户尝试关闭设备管理员权限，木马即创建带有确认按钮的覆盖层 Activity 阻拦用户完成取消操作（须重启进入安全模式方能解除权限并卸载）。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

---

### 真实样本静态逆向与代码对抗特征

* **分发与通信对抗**：APK 下载路径按小时动态轮转；常规 C2 通信加密，但覆盖层窃取的用户凭据未经校验即直接通过明文立即上报。
* **目标精准匹配与反卸载覆盖**：先上报已安装应用包名，再由 C2 返回 49 个目标应用列表精准触发覆盖层；防卸载机制除依赖 `Device Administrator` 锁死外，还支持服务端下发指令触发拦截用覆盖层 Activity 阻断撤权。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Android Trojan Posing as Flash Player Targets 15+ Major Banks Across Australia, New Zealand, Turkey & US Using Device Admin - SecurityWeek](https://www.securityweek.com/android-trojan-posing-flash-player-targets-banking-apps)
