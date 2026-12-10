# [事件] Sova 假Chrome与加密钱包且集成AES文件加密勒索Android木马

* **攻击类型**：高危权限诱导 · 安卓移动银行木马与移动端勒索软件（MaaS）
* **活跃时间与地区**：2021 年 9 月首次现身地下论坛，2022 年 3 月至 8 月快速迭代至 v4/v5（报告披露于 2022 年 8 月 11 日） · 波及西班牙、美国、英国、菲律宾、意大利、德国、巴西、印度、澳大利亚及日本等全球多国（目标覆盖从初版约 90 款扩张至 v4 超 200 款银行与加密货币钱包/交易所应用；部分 v4 样本移除原独联体排除名单及初期俄乌目标）
* **涉事软件与样本**：恶意家族 `SOVA`（v3 / v4 / v5）；伪装载体包括仿冒 Chrome、Amazon 及 NFT 平台等知名应用图标的恶意 APK（将核心 `.dex` 释放至共享存储 `Android/obb/`）；重点攻击 200 余款金融与加密应用，专设 `Binance` 与 `Trust Wallet` 窃密模块并定向窃取 Gmail、GPay、Google Password Manager Cookie；披露样本 MD5：`0533968891354ac78b45c486600a7890`（SOVA v4）、`ca559118f4605b0316a13b8cfa321f65`（SOVA v4，无 CIS 区域排除表）、`74b8956dc35fd8a5eb2f7a5d313e60ca`（SOVA v5）；披露 C2 与钓鱼基础设施：`socrersutagans[.]site`（v4 C2）、`omainwpatnlfq[.]site`（仿冒目标应用登录页托管服务器）、`satandemantenimiento[.]com`（v5 C2）、`hxxp://wecrvtbyutrcewwretyntrverfd[.]xyz`（v5 C2）；滥用高危能力包括无障碍服务（Accessibility Services）、屏幕截取/录屏、VNC 远程手势注入、覆盖层钓鱼、2FA 拦截及 AES 文件加密（追加 `.enc` 扩展名）。

---

### 攻击链路完整还原（按阶段融合：行为序列 × 真实诱骗原话 × 对应实景截图）

#### 阶段 1：地下论坛商业化推广与知名应用伪装投放

* **行为序列与强迫交互**：
  1. 2021 年 9 月，SOVA 开发者在地下犯罪论坛公开发布木马并列出包含 VNC、2FA 拦截、GIF 无障碍引导与勒索模块在内的演进路线图，持续迭代商业化分发。
  2. 自 2022 年 5 月起，攻击团伙将 SOVA v4 隐藏在仿冒 Chrome、Amazon 及 NFT 平台等知名图标的虚假 Android 应用中投放，重点面向西班牙、菲律宾及欧美等多国金融与加密货币用户。
* **真实诱骗原话 / 界面文案**：

> **【地下论坛 SOVA 作者首发招揽与路线图原文】**
> * `"Coming soon: 1. automatic 3stage injections ... 5. GIF accessibility ... 7. Ransomware (inject for card number) ... 11. VNC 12. 2FA interception"`（即将推出：1. 自动三阶段注入……5. GIF 无障碍引导……7. 勒索软件（卡号注入）……11. VNC 12. 2FA 拦截）
> * `"Our bot is still under testing/development, but we have decided that we are ready to enter the market."`（我们的木马仍处于测试/开发阶段，但我们已决定准备推向市场。）

![阶段 1 实景（报告原图）：SOVA 团伙 2021 年 9 月在地下论坛公布的演进路线图与入市声明](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-445080c75f_99331e75.png)

![阶段 1 实景（报告原图）：SOVA v4 针对全球多国银行与加密应用的目标数量分布热力图](../../../../assets/report_screenshots/p1_perm/www-cleafy-com-445080c75f_aee19cd5.png)

#### 阶段 2：共享目录核心解包与动态目标列表同步

* **行为序列与强迫交互**：
  1. 受害者安装并运行伪装应用后，外壳 APK 将实际承载恶意功能的核心 `.dex` 文件解包并转移存放至设备共享存储目录 `Android/obb/`（取代早期存放于应用私有目录的做法）。
  2. 木马随即将设备上已安装的全部应用列表回传 C2；C2 根据受害者本机环境动态返回需攻击的银行与钱包目标及对应钓鱼页地址，由样本持久化存入本地 XML 配置中。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段具体话术。

#### 阶段 3：滥用无障碍服务实施防卸载锁死

* **行为序列与强迫交互**：
  1. 获取 Android 无障碍服务权限后，SOVA v4 启动重构后的自我保护模块（protections），持续监测受害者在系统内的敏感操作。
  2. 一旦检测到受害者试图通过系统设置卸载该应用或长按桌面图标删除，木马立即滥用无障碍能力拦截交互并强行返回主屏幕，同时弹出误导性 Toast 气泡提示阻止清除。
* **真实诱骗原话 / 界面文案**：

> **【防卸载拦截 Toast 弹窗原文】**
> * `"This app is secured"`（该应用受保护）

#### 阶段 4：覆盖层钓鱼、Cookie 与助记词窃取及 VNC 远程操盘

* **行为序列与强迫交互**：
  1. 当受害者打开受监控的银行或加密应用时，木马弹出仿冒登录及信用卡信息收集覆盖页，同步执行 2FA 验证码拦截与会话窃取。
  2. 启用重构后的 Cookie 窃取机制，定向采集 Gmail、GPay、Google Password Manager 等 Google 核心服务及目标应用的 Cookie（连同 `httpOnly` 属性与过期时间一并外传）。
  3. 针对 Binance 交易所与 Trust Wallet 钱包启动专属窃密模块，收集账户余额、应用内交互操作以及用于恢复钱包的助记词（seed phrase）。
  4. 借助 SOVA v4 新增的截屏/录屏与 VNC 能力并结合无障碍权限，攻击者可在受感染设备上直接下发点击、滑动、复制/粘贴指令，并展示遮屏覆盖层隐藏后台欺诈转账画面。
* **真实诱骗原话 / 界面文案**：原文未逐字披露覆盖层表单内具体的钓鱼文案。

#### 阶段 5：移动端 AES 文件加密勒索（SOVA v5）

* **行为序列与强迫交互**：
  1. 在随后捕获的 SOVA v5 变种中，开发者大幅重构代码并实装早期路线图承诺的移动端勒索模块（报告分析时仍处于开发完善阶段，暂未合入 v4 的 VNC 模块）。
  2. 触发后，勒索模块对受感染移动设备内的个人及业务文件执行 AES 加密，并将加密文件重命名追加 `.enc` 后缀，试图在金融盗刷之外叠加数据勒索变现。
* **真实诱骗原话 / 界面文案**：原文未披露本阶段勒索赎金通知的具体文案。

---

### 真实样本静态逆向与代码对抗特征

* **载荷迁移与动态配置架构**：外壳 APK 仅负责释放真实 `.dex` 载荷，v4 将释放路径迁移至共享存储 `Android/obb/`；同时废弃早期硬编码在 `assets/packageList.txt` 的静态目标表，改为安装后上报已装应用并由 C2 动态下发目标钓鱼地址写入本地 XML。
* **v4 与 v5 关键能力演进特征**：
  1. **v4 远控与对抗增强**：在延续 v3 C2 通信基础上新增 `vncinfo` 指令，集成屏幕投射/录制、无障碍模拟手势与遮屏覆盖层；重构 Cookie 窃取器（细分 Google 服务清单与元数据）及无障碍防卸载保护逻辑；针对 Binance 与 Trust Wallet 新增独立窃密组件；部分样本移除原 CIS 排除清单。
  2. **v5 重构与勒索化扩展**：对代码架构与 C2 指令集进行大规模重构，引入基于 AES 算法遍历加密设备文件并追加 `.enc` 后缀的勒索模块；样本仍保留大量回传至 C2 的调试日志，印证其处于持续敏捷迭代状态。

---

### 来源清单（权威网页 + 真实样本归档）

* **权威网页报告**：
  * [SOVA malware is back and is evolving rapidly - Cleafy Labs](https://www.cleafy.com/cleafy-labs/sova-malware-is-back-and-is-evolving-rapidly)
