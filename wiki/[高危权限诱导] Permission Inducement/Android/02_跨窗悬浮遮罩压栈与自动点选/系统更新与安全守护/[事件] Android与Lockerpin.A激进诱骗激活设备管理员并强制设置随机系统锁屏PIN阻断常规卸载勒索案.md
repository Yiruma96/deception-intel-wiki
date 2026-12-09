# [事件] Android与Lockerpin.A激进诱骗激活设备管理员并强制设置随机系统锁屏PIN阻断常规卸载勒索案

* **攻击类型**：Android 锁屏勒索软件（恶意悬浮窗覆盖劫持激活设备管理员、防撤销自保与强杀安全软件进程、强制篡改随机系统锁屏 PIN 码）
* **活跃时间与地区**：2015 年 9 月 10 日 ESET 公开披露（继 2014 年首款文件加密勒索软件 Simplocker 后的锁屏演进型） · 主要集中于美国（ESET LiveGrid 统计显示美国感染设备占比超过 **75%**，呈从俄语区向北美转移趋势） · 勒索金额为 **\$500 美元**（`$US500`）。
* **涉事软件与样本**：
  * **恶意家族**：`Android/Lockerpin.A`。
  * **伪装载体与分发渠道**：在已知观测案例中均伪装为成人视频播放应用 `"Porn Droid"`；未上架官方 Google Play 商店，主要通过第三方应用市场、盗版软件论坛（warez forums）及 BT 种子（torrents）传播。
  * **关联目标与对抗对象**：伪装界面内嵌跳转链接 `http://redtube.com`；针对性监控 `com.android.settings`（Android 系统设置）以阻断卸载，并尝试强杀 `ESET Mobile Security`、`Avast` 与 `Dr.Web` 三款移动安全应用进程。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：社工伪装与第三方渠道诱导侧载

* **行为序列与强迫交互**：
  1. 攻击者利用色情视频需求实施社会工程学引流，将恶意 APK 包装为成人视频播放应用 `"Porn Droid"`。
  2. 通过第三方应用市场、盗版论坛及 BT 种子诱骗美国为主的 Android 用户下载并完成侧载安装。
* **真实诱骗原话 / 界面文案**：

> **【伪装应用名称】**
> * `"Porn Droid"`（假冒成人视频播放器应用）

#### 阶段 2：覆盖窗口伪装诱骗激活设备管理员权限

* **行为序列与强迫交互**：
  1. 恶意软件安装启动后，尝试申请系统设备管理员（Device Administrator）权限。区别于早期版本依赖用户主动点击授权，本变体采用激进的点击劫持覆盖策略。
  2. 恶意软件在底层原生“激活设备管理员”系统窗口上方，精确叠加一个伪装成 Google 驱动的系统“更新补丁安装”界面；当受害者点击底部看似无害的 `"Continue"` 按钮时，实际穿透并触发了底层窗口中对设备管理员权限的激活确认。
* **真实诱骗原话 / 界面文案**：

> **【恶意覆盖层伪装系统更新界面原文】**
> * 标题：`"Update patch installation"`（更新补丁安装）
> * 正文：`"Click Activate button in the next window . Given operation can’t be cancelled. Additional information you can find here: http://redtube.com"`（请在下一个窗口点击激活按钮。该操作无法取消。更多信息可在此查看：`http://redtube.com`）
> * 底部标识与按钮：`"Powered by Google"` / `"Continue"`（继续）

![阶段 2 实景（报告原图）：Lockerpin.A 伪装为「Update patch installation」覆盖层诱导点击「Continue」以静默激活设备管理员](../../../../assets/report_screenshots/p1_perm/www-eset-com-aa40404a7c_ddd71112.png)

#### 阶段 3：展示虚假涉黄勒索警告并强制设置随机系统锁屏 PIN

* **行为序列与强迫交互**：
  1. 成功获取设备管理员权限后，木马立即展示全屏虚假执法/违规警告窗口，诬称受害者浏览及持有违禁色情内容，要求支付 \$500 美元赎金。
  2. 与早期仅靠死循环置顶窗口锁屏的木马不同，该样本直接调用设备管理接口为手机强制设置全新的系统锁屏 PIN 码，并将屏幕锁死。
  3. 该 PIN 码在端侧随机生成且**不会回传给攻击者**；一旦触发锁屏，即便后续进入安全模式或通过 ADB 卸载木马，无论是机主还是攻击者均无法获知解锁 PIN。对于未 Root 且未部署企业 MDM 解锁方案的设备，几乎只能通过恢复出厂设置并清空全部个人数据来恢复使用。
* **真实诱骗原话 / 界面文案**：

> **【原文转述话术】**
> * 弹窗指控受害者浏览及持有违禁色情内容，勒索要求支付 \$500 美元（\$US500）赎金以解除锁定。

#### 阶段 4：防撤销回环、设置监控与强杀安全软件进程

* **行为序列与强迫交互**：
  1. **设备管理员防撤销回环**：样本预先注册了设备管理员停用回调函数；一旦用户尝试在系统设置中取消其设备管理员权限，木马立即再次弹出伪装覆盖窗口，诱导点击 `"Continue"` 重新激活特权。
  2. **阻断设置卸载与强杀杀毒进程**：后台持续监控系统设置包 `com.android.settings`，阻止用户通过内置应用管理器常规卸载；同时在用户试图停用管理员权限时主动尝试查杀正在运行的 `ESET Mobile Security`、`Avast` 和 `Dr.Web` 进程以逃避清除。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段新增独立话术（复用了与激活阶段同类的覆盖诱导交互）。

---

### 真实样本静态逆向与代码对抗特征

* **隐蔽叠加与自保对抗机制**：
  * **覆盖劫持（Tapjacking / Overlay Hijacking）**：利用与系统激活对话框重叠的欺骗性窗口，将“继续补丁安装”的点击动作映射到底层系统设备管理员授权。
  * **自保护进程与设置阻断**：在撤销管理员权限回调中触发进程查杀循环（针对 ESET、Avast、Dr.Web）并盯防 `com.android.settings` 界面。
* **应急恢复边界**：报告指出，仅在设备预先具备 Root 权限且开启 USB 调试（`Settings -> Developer options -> USB Debugging`）或部署了可重置密码的企业 MDM 方案时，方可通过删除系统密码存储文件（如 `/data/system/password.key`）并重启绕过随机 PIN 锁屏；普通未 Root 设备无解，只能恢复出厂设置。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [Aggressive Android ransomware spreading in the USA - ESET](https://www.eset.com/blog/en/home-topics/cybersecurity-protection/aggressive-android-ransomware-spreading-in-the-usa)
* [Aggressive Android ransomware spreading in the USA - ESET Research](https://www.welivesecurity.com/2015/09/10/aggressive-android-ransomware-spreading-in-the-usa)
