# McAfee Labs剖析印度仿冒银行APK双重收割链（2025-08）：假Play商店更新页、动态加载DEX与FCM静默挖矿

- **追踪批次**：`Hop-189A`（Android 高危权限诱导专项）
- **涉及地区**：印度 / 南亚
- **披露/更新时间**：2025-08-04
- **§0 准入自检**：具备完整App/界面诱骗环节（仿冒印度金融站点提供Get App侧载，启动首屏伪装Google Play Store更新页，随后展示高仿银行卡核验表单套取卡号/CVV/有效期并给出48小时邮件确认假提示），具备四阶段交互链与端侧检测规则。

## 1. 机制与诱骗面综述

McAfee Labs于2025年8月披露面向印度印地语金融用户的Android双重收割木马活动。攻击者搭建直接引用官方金融网站图片与JS资源的高仿钓鱼站，仅额外植入“Get App/Download”按钮诱骗用户侧载APK。应用启动首屏伪装成Google Play Store应用更新界面以建立合法错觉，同时在后台使用XOR密钥解密`assets`目录中的加密DEX加载器并动态载入内存；随后弹出高仿金融卡片管理页面，套取姓名、卡号、CVV与有效期并显示“48小时内邮件确认”的拖延话术，同时通过Firebase Cloud Messaging（FCM）远程指令拉取外部二进制执行XMRig门罗币挖矿。

## 2. 端侧四阶段交互链

1. **官方资源热链钓鱼与侧载**：钓鱼网站直接加载正规印度金融机构的官方图片与脚本，仅注入“Get App/Download”按钮诱导用户下载并侧载恶意APK。
2. **假Google Play更新页与动态DEX加载**：启动后首屏展示酷似Google Play Store的更新界面麻痹受害者，同时后台XOR解密`assets`内嵌载荷并动态加载二阶段恶意DEX。
3. **高仿银行卡表单凭证收割**：二阶段DEX渲染高仿金融App卡片核验页，诱骗用户输入持卡人姓名、卡号、CVV及有效期；提交后展示“48小时内收到确认邮件”的虚假卡片管理页拖延报案。
4. **FCM远程指令驱动静默挖矿**：清单声明的Firebase消息服务接收远程FCM推送后，轮询3个硬编码URL下载加密二进制，并传入标准XMRig命令行参数后台挖掘Monero。

## 3. 核心要点提炼

- 采用“首屏伪装Google Play更新页+提交后48小时等待提示”的双端心理安抚设计，极大延长恶意App在设备上的存活时间。
- 通过`assets`加密DEX动态加载规避静态查杀，再以合法的FCM推送通道作为挖矿开关，隐蔽触发二阶段变现。
- 集银行卡全要素窃取与隐蔽门罗币挖矿于一体，实现单设备双重变现。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

- **SG（安全卫士/安装管控）**：对非Google Play来源的金融类APK实施高危侧载拦截，并标记`assets`中携带高熵加密文件且具备动态`DexClassLoader`加载特征的样本。
- **HSDR（端侧行为检测）**：建立“动态加载DEX -> 渲染银行卡号/CVV采集窗 -> 接收FCM消息后下载外部ELF并以XMRig参数拉起子进程”的多阶段行为阻断规则。
- **page-tagger（界面语义识别）**：识别非Play商店进程渲染的“假Google Play更新页”及要求完整填写卡号+CVV+有效期的非官方银行表单页面。
- **3B Agent（端侧智能决策）**：发现侧载App伪造应用商店更新界面或索取银行卡CVV时，立即触发高危钓鱼遮罩提醒并阻断表单提交。

## 5. 一手验证来源

- [Android Malware Targets Indian Banking Users to Steal Financial Info and Mine Crypto - McAfee Labs](https://www.mcafee.com/blogs/other-blogs/mcafee-labs/android-malware-targets-indian-banking-users-to-steal-financial-info-and-mine-crypto/)
