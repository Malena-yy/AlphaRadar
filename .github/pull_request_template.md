## 读者能看到什么变化

<!-- 简述影响范围和理由。论文或状态变化请附公开来源、文献版本及对应章节、公式、表格或官方页面。 -->

## 提交前检查

- [ ] 已核对受影响的登记、笔记、专题和引用。新增工作已按编号、题名与正式版本去重
- [ ] 已检查读者入口和证据边界，移除内部记录、本地路径、模板占位符、论文 PDF 和非公开材料
- [ ] 已运行 `python scripts/build_index.py` 并复核生成差异
- [ ] `python scripts/build_index.py --check` 和 `python scripts/check_links.py` 通过
- [ ] `python -m unittest discover -s tests` 和 `git diff --check` 通过，脚本改动有对应的行为测试
