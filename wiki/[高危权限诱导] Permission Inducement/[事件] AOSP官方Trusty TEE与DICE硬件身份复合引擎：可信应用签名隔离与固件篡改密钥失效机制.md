# [事件] AOSP官方Trusty TEE与DICE硬件身份复合引擎：可信应用签名隔离与固件篡改密钥失效机制

- **追踪批次**：`Hop-157A`
- **涉及地区**：全球
- **披露/更新时间**：2026-12
- **§0 准入自检**：AOSP官方文档Trusty TEE（2026-09-30更新）与DICE（2026-12-01更新）确立了基于Little Kernel隔离的签名可信应用运行环境与基于ROM测量值+Unique Device Secret（UDS）的硬件身份复合引擎，为端侧识别“假硬件级安全检测/假TEE密钥修复”恐吓诱权及异常刷机环境提供底层信任根基线。

## 1. 机制与诱骗面综述

综合AOSP官方《Trusty TEE》与《Device Identifier Composition Engine (DICE)》规范：Trusty是基于Little Kernel构建的开源独立TEE操作系统，与Android主系统并行运行在同一处理器的硬件隔离安全世界中，仅允许经过密码学签名的非特权可信应用（TA）访问受限硬件资源；DICE则从只读启动ROM出发，将每一阶段固件的哈希测量值、配置参数与芯片唯一设备密钥（Unique Device Secret, UDS）经由密钥派生函数（KDF）逐级复合，确保任何固件层篡改都会立即改变下游全部阶段的设备身份证书与密钥链。这一硬件信任根设计意味着普通Android用户态应用完全无权干预TEE或修复底层芯片信任链；在野高危权限诈骗App却常借“检测到手机TEE安全芯片异常/硬件密钥即将失效，请立即授予设备管理器与无障碍权限执行底层修复”的伪专业话术，诱导非技术用户交出终端最高控制权。

## 2. 端侧四阶段交互链

1. 恶意安全检测或假客服远控App在启动后展示伪造的“底层TEE安全环境与芯片证书扫描”进度界面，宣称设备硬件信任链已被入侵或受损 → 2. 页面以倒计时方式恐吓用户“若不立即修复，银行卡与本地密钥将被锁定”，引导点击“启动一键可信环境修复” → 3. 按钮实际跳转系统设置，连环诱导用户激活设备管理器（Device Admin）、授予无障碍服务并开启屏幕共享以便“工程师远程校验” → 4. 权限到手后，攻击者完全接管设备并在受害者注视伪造的“TEE修复进度条”遮罩期间于后台静默完成金融盗刷

## 3. 核心要点提炼

> Trusty TEE与DICE硬件信任链完全独立于Android用户态运行，任何第三方App以“修复TEE安全芯片/重置硬件证书”为由索取无障碍、设备管理器或录屏权限均属100%伪技术恐吓诱骗。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应利用硬件Key Attestation与DICE证书链核验真实设备完整性，防止恶意应用伪造系统安全状态；page-tagger与3B Agent需将“TEE安全芯片异常/硬件密钥修复”等伪底层恐吓话术与无障碍/Device Admin/MediaProjection权限跳转建立强风险规则；HSDR应在遮罩进度条叠加期间阻断后台敏感金融界面的非人类自动点击。

## 5. 一手验证来源

- [Trusty TEE | Android Open Source Project](https://source.android.com/docs/security/features/trusty)
- [Device Identifier Composition Engine (DICE) | Android Open Source Project](https://source.android.com/docs/security/features/dice)
