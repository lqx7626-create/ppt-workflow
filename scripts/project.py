"""Create a portable project and check storyboard time budgets."""
from pathlib import Path
import argparse

templates = {
"00-项目说明": "## 受众、目标与时限\n\n## 明确要求、评分依据和假设\n\n## 核心观点与交付格式\n\n## 已定决策、理由与否决方案\n\n## 当前阶段、版本与下一步",
"01-资料与选题": "## 候选选题与取舍\n\n|主张|证据|来源及位置|适用范围|核实状态|\n|---|---|---|---|---|",
"02-核心观点与逻辑": "## 核心观点\n\n## 开场问题与论证顺序\n\n## 案例作用与反例\n\n## 结尾与方向确认",
"03-逐页分镜": "每页一行，连续编号，末列填正整数。单元格内使用全角竖线。\n\n|页码|标题|任务与要点|屏幕文案|口头说明|视觉与素材|初始画面与点击顺序|过渡句|秒数|\n|---|---|---|---|---|---|---|---|---|",
"04-演讲稿": "## 按页讲稿与点击提示\n\n## 内容核查与试讲记录",
"05-视觉设计规范": "## 比例、字体、色彩与版式\n\n## 素材来源与备用方案\n\n## 样稿与视觉确认",
"06-验收清单": "|检查项|状态|页码、证据与修复记录|\n|---|---|---|\n"+"".join(f"|{x}|未验证||\n" for x in ["论证与来源","逐页渲染","打开与备注","动画实播","音视频","预算核算","真实试讲","交付文件"])
}
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("action",choices=["init","check"])
p.add_argument("directory",type=Path)
p.add_argument("limits",nargs="*",type=int)
a=p.parse_args()
root=a.directory
if a.action=="init":
    if a.limits: p.error("init 不需要时间范围")
    for folder in ["references","assets/images","assets/videos","assets/icons","source","outputs"]:
        (root/folder).mkdir(exist_ok=True,parents=True)
    for name,body in templates.items():
        try:
            with (root/(name+".md")).open("x",encoding="utf-8") as out:
                out.write("# "+name[3:]+"\n\n"+body+"\n")
        except FileExistsError:
            print("保留",name)
    print(root.resolve())
else:
    if a.limits and (len(a.limits)!=2 or not 0<=a.limits[0]<=a.limits[1]):
        p.error("请输入最短秒数和最长秒数")
    path=root/"03-逐页分镜.md"
    if not path.is_file(): p.error("未找到分镜表")
    count=total=0
    for n,line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(),1):
        if not line.strip().startswith("|"): continue
        cells=[v.strip() for v in line.strip().strip("|").split("|")]
        if cells[0]=="页码" or set(cells[0])<=set(":-") and cells[0]: continue
        if len(cells)!=9 or cells[0]!=str(count+1) or not cells[-1].isdecimal() or int(cells[-1])<1:
            p.error(f"第 {n} 行需九列、连续页码、正整数秒数")
        count+=1
        total+=int(cells[-1])
        print(f"{count:02}  {cells[1]}  +{cells[-1]}s  {total//60}:{total%60:02}")
    if not count: p.error("尚无分镜数据")
    print(f"{count} 页，共 {total} 秒")
    if a.limits and not a.limits[0]<=total<=a.limits[1]:
        raise SystemExit("超时 "+str(total-a.limits[1])+" 秒" if total>a.limits[1] else "不足 "+str(a.limits[0]-total)+" 秒")
