# [事件] DoubleLocker安卓勒索木马伪装Flash更新诱导无障碍并静默激活设备管理器重置锁屏码案

* **攻击类型**：高危权限诱导 / Android 滥用无障碍服务（Accessibility Service）静默激活设备管理器并篡改默认桌面与锁屏 PIN 码的新型勒索木马（Ransomware）
* **活跃时间与地区**：2017 年 10 月披露（ESET 研究员 Lukáš Štefanko 于 2017-10-13 在 ESET 研究博客、2017-10-16 在 WeLiveSecurity 访谈披露；其银行木马与加密勒索融合的测试版“ransom-banker”早在 2017 年 5 月已在野出现） · 全球范围内通过沦陷网站面向 Android 设备传播 · 定量指标：勒索赎金为 **0.0130 BTC**（报告发布时约合 **54 美元 / USD 54**），限时 **24 小时**内支付。
* **涉事软件与样本**：
  * **恶意家族与检出名称**：**DoubleLocker**（ESET 检出名 `Android/DoubleLocker.A`），衍生自成熟的 Android 银行木马家族（剥离了直接窃取银行/PayPal 资金模块，专注设备锁死与文件加密勒索）。
  * **伪装应用与无障碍服务名称**：安装包伪装为 **Adobe Flash Player**；注册的无障碍服务伪装名称为 **`"Google Play Service"`**。
  * **高危权限与驻留接口**：Android 无障碍服务（Accessibility Service）、设备管理员权限（Device Administrator）、默认主屏幕应用（Default Home application / launcher）、锁屏 PIN 码篡改、主存储 AES 加密（扩展名 `.cryeye`）。
  * **样本 SHA-1 哈希**：`01d962f809ae061d1895cf71db9eeb07900929b8`。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：被入侵网站推送伪装 Adobe Flash Player 更新包（接触与引流）

* **行为序列与强迫交互**：
  1. 攻击者复用了既有银行木马母体的传播体系，利用被入侵的网站（compromised websites）向访问者投放恶意 Android 安装包。
  2. 该安装包主要伪装成 **Adobe Flash Player**，诱导目标用户下载并侧载安装到手机端。
* **真实诱骗原话 / 界面文案**：原文未披露被入侵网站投放页面上的具体诱骗文字（报告指出其主要以伪装 Adobe Flash Player 形式分发）。

#### 阶段 2：首次启动诱导开启冒名「Google Play Service」的无障碍服务（权限诱导）

* **行为序列与强迫交互**：
  1. 应用安装后一经启动，便向受害者发出权限激活请求，引导其在系统无障碍设置中启用木马注册的无障碍辅助服务。
  2. 攻击者将该无障碍服务名称伪装为 **`"Google Play Service"`**，利用用户对谷歌核心服务名称的信任骗取点击授权。
* **真实诱骗原话 / 界面文案**：

> **【无障碍服务伪装名称原话】**
> * `"Google Play Service"`（木马在启动后请求用户激活名为“Google Play Service”的无障碍服务，以冒充系统合法服务。）

#### 阶段 3：滥用无障碍自动点击静默激活设备管理器与篡改默认桌面（越权控制）

* **行为序列与强迫交互**：
  1. 借助无障碍服务允许应用代用户点击系统对话框按钮与菜单的特性，DoubleLocker 在拿到权限后，**未经用户同意**便静默完成两项高危提权与持久化设置：
     * 自动点击批准自身的 **设备管理员权限（Device Administrator）**，增加卸载难度；
     * 将自身设置为系统的 **默认桌面启动器（Default Home application / launcher）**。
  2. 此后，只要受害者按动 Home 键，系统就会自动再次拉起 DoubleLocker 并重新锁死屏幕，且用户在不知情的情况下反复主动触发木马运行。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术（此阶段由无障碍服务在后台直接模拟点击系统确认对话框静默完成）。

#### 阶段 4：随机重置锁屏 PIN 码、AES 全盘加密并弹出勒索通告（锁死与收割）

* **行为序列与强迫交互**：
  1. **不可逆随机锁屏**：DoubleLocker 强制将设备锁屏 PIN 码更改为一个随机值，且攻击者既不存储也不回传该密码，导致受害者与安全研究员均无法推算还原；只有付款后，攻击者才可远程重置设备 PIN 码解锁。
  2. **AES 文件加密**：同时利用实现严谨的 AES 加密算法加密设备主存储目录（primary storage directory）下的全部文件，并在文件末尾附加 **`.cryeye`** 扩展名（无攻击者密钥则无法解密）。
  3. **勒索施压与抗清除诱导**：屏幕弹出勒索消息，要求受害者在 **24 小时**内支付 **0.0130 BTC**（约 54 美元），恐吓用户不得删除或屏蔽该软件，甚至诱导关闭手机杀毒软件；若逾期未付，文件不会被删除但会保持永久加密状态。
* **真实诱骗原话 / 界面文案**：

> **【勒索通告原话（ESET 报告引述）】**
> * `"Without [the software], you will never be able to get your original files back"`（“如果没有[该软件]，您将永远无法找回您的原始文件”）
>
> **【原文转述话术（勒索付款要求与干扰查杀说辞）】**
> * 勒索弹窗要求受害者在 24 小时内支付 0.0130 BTC（约合 54 美元），警告不可移除或拦截木马，并建议受害者禁用其安装的安全/杀毒软件。

![阶段 4 实景（报告原图）：DoubleLocker 加密受感染 Android 设备主存储截图文件后均附加 .cryeye 扩展名](../../../../assets/report_screenshots/p1_perm/www-eset-com-8c01051aaa_5f46c8fd.png)

---

### 真实样本静态逆向与代码对抗特征

1. **首创性架构与“ransom-banker”演进脉络**：
   * DoubleLocker（SHA-1：`01d962f809ae061d1895cf71db9eeb07900929b8`）是已知**首款**同时通过更改锁屏 PIN 与加密文件实施双重勒索的 Android 恶意软件，也是**首款**滥用 Android 无障碍服务传播/提权运行的勒索软件。
   * 在 WeLiveSecurity 深度访谈中，Lukáš Štefanko 指出：虽然分析样本存在若干代码漏洞（bugs），但其核心感染与勒索机制运转有效；更值得警惕的是其源自成熟银行木马底座——通常僵尸网络控制者为保住点击欺诈等长期“现金牛”收益，很少投放会迫使机主恢复出厂设置的 PIN 锁屏勒索载荷，但 ESET 已在 2017 年 5 月捕获过兼具金融账户窃密与文件加密勒索的“ransom-banker”在野测试样本，预示“先掏空网银/PayPal 再双锁勒索”的复合威胁趋势。
2. **对抗清除与技术处置边界**：
   * 常规终端在感染 DoubleLocker 后唯一可行的彻底清除方式是**恢复出厂设置（factory reset）**。
   * 仅当设备提前已获得 Root 权限且在木马激活前开启了调试模式时，才能通过 ADB 连接删除 Android 存储锁屏 PIN 的系统文件解锁屏幕，再重启进入安全模式（Safe Mode）解除设备管理员权限并卸载木马；即便如此，已被 `.cryeye` AES 加密的本地文件仍无法无密钥恢复。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [ESET Research: DoubleLocker - Innovative Android Ransomware](https://www.eset.com/blog/en/home-topics/device-protection/doublelocker-innovative-android-malware)
  * [ESET WeLiveSecurity: DoubleLocker Android ransomware explained](https://www.welivesecurity.com/2017/10/16/doublelocker-android-malware-explained)
