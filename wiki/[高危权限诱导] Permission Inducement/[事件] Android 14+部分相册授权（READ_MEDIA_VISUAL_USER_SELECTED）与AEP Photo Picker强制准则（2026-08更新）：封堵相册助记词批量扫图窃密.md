# [事件] Android 14+部分相册授权（READ_MEDIA_VISUAL_USER_SELECTED）与AEP Photo Picker强制准则（2026-08更新）：封堵相册助记词批量扫图窃密

- **追踪批次**：`Hop-156A`
- **涉及地区**：全球
- **披露/更新时间**：2026-08
- **§0 准入自检**：综合Android 14部分照片视频访问、Photo Picker规范及2026年8月AEP-PP-GAA强制准则，要求常规选图流程必须采用免权限系统Photo Picker，彻底戳穿窃密/催收App拒绝Photo Picker强索全量相册读取以批量扫描助记词与身份证截图的真实企图。

## 1. 机制与诱骗面综述

综合Android Developers官方《Grant partial access to photos and videos》、《Photo picker》与《AEP guideline: Photo Picker》（2026年8月26日更新）：Android 14+引入Selected Photos Access（READ_MEDIA_VISUAL_USER_SELECTED），允许用户仅向应用开放选中的单张/多张图片而非整机相册；更进一步，2026年8月发布的AEP-PP-GAA准则明确要求所有涉及选图的主流程必须集成标准或嵌入式Android Photo Picker（免申请任何存储权限、且单应用持久媒体授权上限封顶5,000项），除非向商店提交充分证据证明核心功能确需批量操作全量相册。这使SparkCat等OCR相册助记词窃密木马试图索要全量READ_MEDIA_IMAGES的行为在静态与运行时均无所遁形。

## 2. 端侧四阶段交互链

1. OCR窃密木马（如SparkCat类）伪装为美食外卖、AI修图或客服工单App，宣称仅需上传一张图片却刻意不使用免权限Android Photo Picker → 2. 在Android 14+弹窗弹出“选择照片和视频 / 全部允许”选项时，恶意App反复以“部分授权会导致上传失败”话术诱导受害者点击“全部允许” → 3. 一旦获得全量相册读取权，恶意程序立即在后台运行OCR扫描相册中全部加密货币助记词截图与银行卡照片回传C2 → 4. 端侧SG与3B Agent可直接依据AEP-PP-GAA准则拦截常规上传类应用强索全量READ_MEDIA_IMAGES并引导改选“仅允许选定照片”

## 3. 核心要点提炼

> Android 2026年8月AEP-PP-GAA准则强制常规选图采用免权限Photo Picker，任何以“上传单图”为由诱骗授予全量相册读取的应用均为高危相册窃密特征。

## 4. 防御与检测落地（SG + HSDR + page-tagger + 3B Agent）

端侧SG应对非相册管理/非备份类应用申请全量READ_MEDIA_IMAGES叠加OCR推理库（如ML Kit/Tesseract）直接标记为高危助记词窃密木马。

## 5. 一手验证来源

- [Grant partial access to photos and videos - Android Developers](https://developer.android.com/about/versions/14/changes/partial-photo-video-access)
- [Photo picker | App data and files - Android Developers](https://developer.android.com/training/data-storage/shared/photo-picker)
- [AEP guideline: Photo Picker | Apps Experience Program - Android Developers](https://developer.android.com/distribute/aep/aep-req-photo-picker)
