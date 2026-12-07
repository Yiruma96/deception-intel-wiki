# [事件] Android HCE主机卡模拟（Host-based card emulation）与AID路由架构：揭示NFC贴卡中继盗刷（NGate与GhostTap）的底层通信机理

- **追踪批次**：`Hop-153A`
- **涉及地区**：全球
- **披露/更新时间**：2026-11
- **§0 准入自检**：Android官方HCE与NFC概览详述主机卡模拟将POS读卡器APDU绕过安全元件（SE）直接路由至宿主CPU与普通Android应用Service处理，配合读卡器模式（Reader/Writer）构成NFC中继盗刷木马“受害端读卡+同伙端HCE模拟刷POS”的双端技术闭环。

## 1. 机制与诱骗面综述

综合Android Developers官方《Host-based card emulation overview》与《NFC overview》（2026年11月16日更新）：Android支持读卡/写卡模式与主机卡模拟（HCE）模式；在HCE架构下，NFC控制器依据ISO/IEC 7816-4的Application ID（AID）路由表，绕过硬件安全元件（SE）直接将POS终端发来的SELECT AID与后续全部APDU报文转发至宿主CPU上的普通Android应用Service，且无需前台打开界面即可后台响应（除非显式设置android:requireDeviceUnlock=true）。这一免硬件SE的灵活架构正是NFC中继盗刷木马的核心底座——受害者手机被诱导运行读卡端App读取实体银行卡APDU，经网络实时转发至境外同伙手机上的HCE模拟端在真实POS/ATM上贴机完成盗刷。

## 2. 端侧四阶段交互链

1. 诈骗分子伪装银行风控客服，诱导受害者侧载假“银行安全核验”APK（启用NFC读卡模式）并声称“为解除冻结请将银行卡紧贴手机背面并输入取款密码” → 2. 受害端App读取卡片EMV/AID响应并经WebSocket实时转发至境外同伙手机 → 3. 同伙手机运行实现Android HCE服务的恶意中继App，将收到的APDU原样模拟回传给线下POS机或ATM完成毫秒级无卡盗刷 → 4. 端侧防线需在Android 18细粒度门禁普及前，通过“侧载APK + 贴卡引导UI + 活跃NFC ISO-DEP通信并发外联”精准阻断中继盗刷

## 3. 核心要点提炼

> Android HCE将NFC读卡器APDU绕过安全元件直达宿主CPU应用Service，与NFC读卡模式配对构成了NGate/GhostTap类跨国实时贴卡中继盗刷的技术闭环。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应对非官方银行/公交卡签名应用在NFC IsoDep会话活跃期间同步发起低延迟WebSocket/TCP外联的行为触发NFC中继盗刷即时阻断。

## 5. 一手验证来源

- [Host-based card emulation overview | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/nfc/hce)
- [NFC overview | Connectivity - Android Developers](https://developer.android.com/develop/connectivity/nfc)
