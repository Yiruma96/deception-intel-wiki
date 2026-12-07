# [事件] Android 17 Beta 4安全加固（2026-04）：Safer DCL扩展至原生.so库强制只读、默认启用证书透明度（CT）与大屏防锁定方向

- **追踪批次**：`Hop-154A`
- **涉及地区**：全球
- **披露/更新时间**：2026-04
- **§0 准入自检**：Android 17 Beta 4官方博客明确将Android 14的安全动态代码加载（Safer DCL）扩展至System.load()加载的原生.so库（非只读直接抛UnsatisfiedLinkError），并默认全局启用证书透明度（CT），重创二阶段热释放原生木马与伪造CA中间人。

## 1. 机制与诱骗面综述

Android Developers官方博客《The Fourth Beta of Android 17》（2026年4月16日发布）披露了面向高级银行木马与多阶段Dropper的两项底层硬核升级：一是安全动态代码加载（Safer DCL）从DEX/JAR正式扩展至所有经System.load()加载的原生动态库（.so），凡未标记只读的可写原生库一律抛出UnsatisfiedLinkError拒绝加载，直接打击木马运行时从C2下载解密并修改本地.so执行隐蔽Hook或提权的常见套路；二是将证书透明度（Certificate Transparency）由Android 16的可选升级为默认全局强制开启，压缩伪造CA中间人静默劫持空间。

## 2. 端侧四阶段交互链

1. 高阶Android银行木马与远控Dropper为躲避静态扫描，常在落地后从C2拉取加密原生.so库写入可写数据目录并借System.load()动态加载执行Hook → 2. Android 17 Safer DCL强制要求所有System.load()加载的原生库必须为只读文件，同时默认启用证书透明度阻断非透明伪造证书 → 3. 攻击者被迫改用预先标记只读或转向纯社会工程学诱导与无障碍界面劫持 → 4. 端侧SG应重点监控应用在运行期动态写入可执行/原生库文件后随即修改只读权限并调用System.load()的异常加载链

## 3. 核心要点提炼

> Android 17将Safer DCL安全动态加载扩展至原生.so库强制只读校验并默认启用证书透明度，直击多阶段热释毒木马与伪造CA中间人。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧HSDR应对侧载应用在私有数据目录落地动态.so文件并尝试chmod只读后调用System.load()的二阶段加载行为触发高危恶意载荷拦截。

## 5. 一手验证来源

- [The Fourth Beta of Android 17 - Android Developers Blog](https://developer.android.com/about/versions/17/blog-beta4)
