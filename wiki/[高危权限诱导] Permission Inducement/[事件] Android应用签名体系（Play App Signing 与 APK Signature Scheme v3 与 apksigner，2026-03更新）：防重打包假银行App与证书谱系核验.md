# [事件] Android应用签名体系（Play App Signing / APK Signature Scheme v3 / apksigner，2026-03更新）：防重打包假银行App与证书谱系核验

- **追踪批次**：`Hop-153A`
- **涉及地区**：全球
- **披露/更新时间**：2026-03
- **§0 准入自检**：2026年3月更新的Android应用签名与apksigner规范明确Play App Signing将应用签名密钥与上传密钥分离并托管于Google基础设施、支持APK Signature Scheme v3签名证书谱系，确立端侧识别重打包假银行/假政务APK的签名指纹基准。

## 1. 机制与诱骗面综述

综合Android Developers于2026年3月更新的《Sign your app》与《apksigner》文档：正规上架应用通过Play App Signing将应用签名私钥与开发者上传密钥物理隔离（且私钥一旦托管不可导出），配合APK Signature Scheme v3证书谱系与apksigner全包完整性验签（任何篡改均致签名失效），确保官方分发包不可被第三方伪造签名。在移动诱骗实战中，黑产常反编译正版银行、加密钱包或反诈中心APK植入恶意覆盖层/远控木马后用自签证书重新打包，再通过钓鱼网页诱导侧载；端侧基于官方签名证书哈希白名单即可秒级识破重打包假App。

## 2. 端侧四阶段交互链

1. 黑产获取正版银行、钱包或热门工具APK，反编译注入窃密/无障碍/录屏恶意代码后使用自签Keystore借apksigner重新签名打包 → 2. 通过短信钓鱼链接、恶意SEO或假客服聊天诱导受害者下载安装该“最新版官方App” → 3. 由于Play App Signing私钥不可导出，重打包APK的签名证书指纹与官方正版彻底不符（若已装正版还会触发签名冲突无法覆盖安装，攻击者遂诱导先卸载正版） → 4. 端侧SG应对与知名金融/政务应用同名或同图标但签名证书哈希不匹配的侧载APK直接判定为高危仿冒重打包木马

## 3. 核心要点提炼

> Play App Signing隔离托管应用签名私钥与APK Signature Scheme v3全包校验，使任何重打包仿冒银行App必然暴露签名证书指纹背离。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应维护主流银行、钱包与政务App官方签名指纹库，凡包名/应用名/图标高度相似但签名不匹配（或诱导先卸载正版再安装）的APK一律硬拦截。

## 5. 一手验证来源

- [Sign your app | Android Studio - Android Developers](https://developer.android.com/studio/publish/app-signing)
- [apksigner | Android Studio - Android Developers](https://developer.android.com/tools/apksigner)
