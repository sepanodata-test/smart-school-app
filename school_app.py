import flet as ft
import json
import os
import random
from datetime import datetime

class SchoolSmartApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "دستیار هوشمند مدرسه"
        self.page.window_width = 480
        self.page.window_height = 750
        self.page.theme_mode = ft.ThemeMode.LIGHT
        
        # 🌟 Updated to the modern VisualDensity enum name
        self.page.rtl = True  
        self.page.theme = ft.Theme(
            color_scheme_seed=ft.Colors.BLUE_700,
            visual_density=ft.VisualDensity.COMFORTABLE, 
        )
        
        self.load_data()
        
        # Main Layout Container
        self.content_area = ft.Container(padding=15, expand=True)
        
        self.setup_layout()
        self.show_dashboard()

    def load_data(self):
        self.data_file = "school_data.json"
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
            except:
                self.create_default_data()
        else:
            self.create_default_data()
    
    def create_default_data(self):
        self.data = {
            "homeworks": {},
            "grades": [],
            "qa": {
                "سلام": "سلام! چطور میتونم کمکت کنم؟",
                "فتوسنتز چیست": "فرآیند ساخت غذا در گیاهان با استفاده از نور خورشید.",
                "پایتخت ایران": "تهران",
                "۲+۲": "۴",
                "python چیست": "یک زبان برنامه‌نویسی بسیار قدرتمند و محبوب."
            }
        }
        self.save_data()
    
    def save_data(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)

    def setup_layout(self):
        # Premium Bootstrap-like Navbar (.navbar)
        self.app_bar = ft.AppBar(
            leading=ft.Icon(ft.Icons.SCHOOL, color=ft.Colors.WHITE, size=28),
            leading_width=40,
            title=ft.Text("دستیار هوشمند مدرسه", weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE, size=20),
            center_title=False,
            bgcolor=ft.Colors.BLUE_700,
            elevation=4,
        )
        self.page.appbar = self.app_bar
        self.page.add(self.content_area)

    def create_bootstrap_card(self, title, icon, color, bg_color, description, on_click_action):
        """Helper to create sleek, interactive grid items resembling Bootstrap Cards."""
        return ft.Container(
            content=ft.Column([
                ft.Row([
                    ft.Container(
                        content=ft.Icon(icon, color=color, size=24),
                        bgcolor=bg_color,
                        padding=10,
                        border_radius=8
                    ),
                    ft.Text(title, weight=ft.FontWeight.BOLD, size=16),
                ], alignment=ft.MainAxisAlignment.START, spacing=10),
                ft.Text(description, size=12, color=ft.Colors.GREY_600, max_lines=2)
            ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            padding=15,
            bgcolor=ft.Colors.WHITE,
            border_radius=12,
            border=ft.Border.all(width=1, color=ft.Colors.GREY_200),
            shadow=ft.BoxShadow(blur_radius=6, color=ft.Colors.with_opacity(0.05, ft.Colors.BLACK), offset=ft.Offset(0, 3)),
            on_click=on_click_action,
        )

    def show_dashboard(self):
        self.app_bar.actions = [
            ft.IconButton(ft.Icons.LIGHTBULB_CIRCLE, icon_color=ft.Colors.WHITE, on_click=self.get_motivation, tooltip="دریافت انگیزه")
        ]
        
        grid = ft.GridView(
            expand=1,
            runs_count=2,
            max_extent=220,
            child_aspect_ratio=1.2,
            spacing=15,
            run_spacing=15,
        )
        
        # Explicit light accent colors used directly to protect cross-version stability
        grid.controls = [
            self.create_bootstrap_card("مدیریت تکالیف", ft.Icons.BOOK_ROUNDED, ft.Colors.BLUE_600, ft.Colors.BLUE_50, "ثبت و بررسی تکالیف مدرسه", self.manage_homeworks),
            self.create_bootstrap_card("محاسبه نمرات", ft.Icons.ANALYTICS, ft.Colors.GREEN_600, ft.Colors.GREEN_50, "ثبت نمرات و محاسبه دقیق معدل", self.manage_grades),
            self.create_bootstrap_card("برنامه هفتگی", ft.Icons.CALENDAR_MONTH, ft.Colors.ORANGE_600, ft.Colors.ORANGE_50, "مشاهده برنامه کلاس‌ها", self.show_schedule),
            self.create_bootstrap_card("پرسش و پاسخ", ft.Icons.PSYCHOLOGY, ft.Colors.PURPLE_600, ft.Colors.PURPLE_50, "بات هوشمند یادگیرنده کلاسی", self.ask_question),
        ]
        
        banner = ft.Container(
            content=ft.Row([
                ft.Icon(ft.Icons.AUTO_AWESOME, color=ft.Colors.AMBER_700),
                ft.Text("امروز روز فوق‌العاده‌ای برای یادگیریه! ✨", weight=ft.FontWeight.W_500, color=ft.Colors.BLUE_900)
            ], alignment=ft.MainAxisAlignment.CENTER),
            bgcolor=ft.Colors.BLUE_50,
            padding=12,
            border_radius=10,
            margin=ft.Margin.only(bottom=15)
        )

        self.content_area.content = ft.Column([banner, grid], expand=True)
        self.page.update()

    def go_back(self, e):
        self.show_dashboard()

    def manage_homeworks(self, e):
        subject_input = ft.TextField(label="نام درس", hint_text="مثلا: ریاضی")
        task_input = ft.TextField(label="توضیح تکلیف", multiline=True, min_lines=2)
        
        homeworks_list = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
        
        def update_list():
            homeworks_list.controls.clear()
            if self.data["homeworks"]:
                for sub, info in list(self.data["homeworks"].items()):
                    is_done = info.get("completed", False)
                    
                    def make_toggle_callback(s=sub):
                        return lambda e: toggle_homework(s, e.control.value)
                        
                    def make_delete_callback(s=sub):
                        return lambda e: delete_homework(s)

                    homeworks_list.controls.append(
                        ft.Container(
                            content=ft.Row([
                                ft.Checkbox(value=is_done, on_change=make_toggle_callback()),
                                ft.Column([
                                    ft.Text(sub, weight=ft.FontWeight.BOLD, size=14, color=ft.Colors.GREY_800 if not is_done else ft.Colors.GREY_400),
                                    ft.Text(info['task'], size=12, color=ft.Colors.GREY_600 if not is_done else ft.Colors.GREY_400),
                                ], expand=True),
                                ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color=ft.Colors.RED_400, on_click=make_delete_callback())
                            ]),
                            padding=8,
                            border_radius=8,
                            bgcolor=ft.Colors.GREY_50 if not is_done else ft.Colors.GREEN_50,
                            margin=ft.Margin.only(bottom=5)
                        )
                    )
            else:
                homeworks_list.controls.append(ft.Text("📭 هیچ تکلیفی ثبت نشده است.", color=ft.Colors.GREY_500))
            self.page.update()

        def save_homework(e):
            if subject_input.value and task_input.value:
                self.data["homeworks"][subject_input.value] = {"task": task_input.value, "completed": False}
                self.save_data()
                subject_input.value = ""
                task_input.value = ""
                update_list()
                self.show_toast("تکلیف با موفقیت ذخیره شد", "success")

        def toggle_homework(sub, value):
            self.data["homeworks"][sub]["completed"] = value
            self.save_data()
            update_list()
            
        def delete_homework(sub):
            del self.data["homeworks"][sub]
            self.save_data()
            update_list()

        update_list()

        self.content_area.content = ft.Column([
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK_IOS_ROUNDED, on_click=self.go_back),
                ft.Text("📋 مدیریت تکالیف", size=18, weight=ft.FontWeight.BOLD)
            ]),
            subject_input,
            task_input,
            ft.ElevatedButton("💾 افزودن تکلیف جدید", icon=ft.Icons.ADD, on_click=save_homework, bgcolor=ft.Colors.BLUE_600, color=ft.Colors.WHITE, width=float('inf')),
            ft.Divider(height=20),
            ft.Text("لیست تکالیف:", weight=ft.FontWeight.BOLD, size=14),
            homeworks_list
        ], spacing=10)
        self.page.update()

    def manage_grades(self, e):
        subject_input = ft.TextField(label="نام درس", expand=2)
        score_input = ft.TextField(label="نمره (۰-۲۰)", expand=1, keyboard_type=ft.KeyboardType.NUMBER)
        
        grades_list = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
        avg_badge = ft.Container(padding=10, border_radius=8, bgcolor=ft.Colors.GREEN_100)
        avg_text = ft.Text("", size=16, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_800)
        avg_badge.content = avg_text

        def calculate_gpa():
            if self.data["grades"]:
                avg = sum(g["score"] for g in self.data["grades"]) / len(self.data["grades"])
                avg_text.value = f"📈 معدل کل شما: {avg:.2f}"
                avg_badge.visible = True
            else:
                avg_badge.visible = False
            self.page.update()

        def update_grades_ui():
            grades_list.controls.clear()
            for index, g in enumerate(self.data["grades"]):
                def make_delete_grade(idx=index):
                    return lambda e: delete_grade(idx)
                
                grades_list.controls.append(
                    ft.Card(
                        content=ft.ListTile(
                            leading=ft.Icon(ft.Icons.BOOKMARK, color=ft.Colors.GREEN_600),
                            title=ft.Text(g['subject'], weight=ft.FontWeight.BOLD),
                            subtitle=ft.Text(f"ثبت شده در: {g['date'][:10]}"),
                            trailing=ft.Row([
                                ft.Container(content=ft.Text(str(g['score']), weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE), bgcolor=ft.Colors.GREEN_600, padding=6, border_radius=6),
                                ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color=ft.Colors.RED_400, on_click=make_delete_grade())
                            ], tight=True, spacing=5)
                        ),
                        margin=ft.Margin.only(bottom=5)
                    )
                )
            calculate_gpa()

        def add_grade(e):
            if subject_input.value and score_input.value:
                try:
                    score = float(score_input.value)
                    if 0 <= score <= 20:
                        self.data["grades"].append({
                            "subject": subject_input.value,
                            "score": score,
                            "date": str(datetime.now())
                        })
                        self.save_data()
                        subject_input.value = ""
                        score_input.value = ""
                        update_grades_ui()
                    else:
                        self.show_toast("نمره باید بین 0 تا 20 باشد", "error")
                except ValueError:
                    self.show_toast("لطفا نمره را به صورت عددی وارد کنید", "error")
            else:
                self.show_toast("تمام فیلدها را پر کنید", "error")

        def delete_grade(idx):
            self.data["grades"].pop(idx)
            self.save_data()
            update_grades_ui()

        update_grades_ui()

        self.content_area.content = ft.Column([
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK_IOS_ROUNDED, on_click=self.go_back),
                ft.Text("📊 کارنامه و محاسبه نمرات", size=18, weight=ft.FontWeight.BOLD)
            ]),
            ft.Row([subject_input, score_input], spacing=10),
            ft.ElevatedButton("💾 ثبت نمره در کارنامه", icon=ft.Icons.CHECK, on_click=add_grade, bgcolor=ft.Colors.GREEN_600, color=ft.Colors.WHITE, width=float('inf')),
            ft.Divider(),
            avg_badge,
            ft.Text("نمرات ثبت شده:", weight=ft.FontWeight.BOLD),
            grades_list
        ], spacing=10)
        self.page.update()

    def show_schedule(self, e):
        schedule_data = {
            "شنبه": ["ریاضی", "علوم", "فارسی"],
            "یکشنبه": ["انگلیسی", "تاریخ", "ورزش"],
            "دوشنبه": ["ریاضی", "قرآن", "هنر"],
            "سه‌شنبه": ["علوم", "فارسی", "کار و فناوری"],
            "چهارشنبه": ["انگلیسی", "ریاضی", "اجتماعی"],
        }
        
        days_list = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
        
        for day, subjects in schedule_data.items():
            sub_chips = ft.Row([ft.Chip(label=ft.Text(sub), bgcolor=ft.Colors.ORANGE_50) for sub in subjects], wrap=True)
            days_list.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Text(day, weight=ft.FontWeight.BOLD, color=ft.Colors.ORANGE_800, size=14),
                        sub_chips
                    ]),
                    padding=12,
                    border_radius=10,
                    bgcolor=ft.Colors.WHITE,
                    border=ft.Border.all(1, ft.Colors.GREY_200),
                    margin=ft.Margin.only(bottom=8)
                )
            )

        self.content_area.content = ft.Column([
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK_IOS_ROUNDED, on_click=self.go_back),
                ft.Text("🗓️ برنامه هفتگی درسی", size=18, weight=ft.FontWeight.BOLD)
            ]),
            days_list
        ], spacing=10)
        self.page.update()

    def ask_question(self, e):
        question_input = ft.TextField(label="سوال خود را اینجا بنویسید...", expand=True)
        chat_box = ft.Column(scroll=ft.ScrollMode.ALWAYS, expand=True)
        
        teach_container = ft.Column(visible=False, spacing=8)
        teach_input = ft.TextField(label="پاسخ صحیح چیست؟", hint_text="با یاد دادن این پاسخ به بات کمک کنید...")

        def get_answer(e):
            q = question_input.value.strip().lower()
            if not q: return
            
            chat_box.controls.append(ft.Row([
                ft.Container(content=ft.Text(question_input.value, color=ft.Colors.WHITE), bgcolor=ft.Colors.PURPLE_600, padding=10, border_radius=ft.BorderRadius.only(top_left=12, bottom_left=12, top_right=12))
            ], alignment=ft.MainAxisAlignment.END))
            
            found = False
            for key, answer in self.data["qa"].items():
                if key.lower() in q:
                    chat_box.controls.append(ft.Row([
                        ft.Container(content=ft.Text(f"💡 {answer}", color=ft.Colors.BLACK), bgcolor=ft.Colors.GREY_200, padding=10, border_radius=ft.BorderRadius.only(top_left=12, bottom_right=12, top_right=12))
                    ], alignment=ft.MainAxisAlignment.START))
                    found = True
                    teach_container.visible = False
                    break
            
            if not found:
                chat_box.controls.append(ft.Row([
                    ft.Container(content=ft.Text("❌ هنوز پاسخ این سوال را بلد نیستم. لطفا پایین‌تر بهم یاد بدهید!", color=ft.Colors.RED_800), bgcolor=ft.Colors.RED_50, padding=10, border_radius=12)
                ], alignment=ft.MainAxisAlignment.START))
                teach_container.visible = True
            
            question_input.value = ""
            self.page.update()

        def teach_me(e):
            if teach_input.value:
                self.data["qa"][question_input.value.lower()] = teach_input.value 
                self.save_data()
                teach_container.visible = False
                teach_input.value = ""
                chat_box.controls.append(ft.Row([
                    ft.Container(content=ft.Text("🙏 ممنون! این موضوع رو یاد گرفتم.", color=ft.Colors.GREEN_800), bgcolor=ft.Colors.GREEN_50, padding=10, border_radius=12)
                ], alignment=ft.MainAxisAlignment.START))
                self.page.update()

        teach_container.controls = [
            teach_input,
            ft.ElevatedButton("📖 آموزش دادن به برنامه", on_click=teach_me, bgcolor=ft.Colors.PURPLE_600, color=ft.Colors.WHITE, width=float('inf'))
        ]

        self.content_area.content = ft.Column([
            ft.Row([
                ft.IconButton(ft.Icons.ARROW_BACK_IOS_ROUNDED, on_click=self.go_back),
                ft.Text("🤖 پرسش و پاسخ هوشمند", size=18, weight=ft.FontWeight.BOLD)
            ]),
            ft.Container(content=chat_box, border=ft.Border.all(width=1, color=ft.Colors.GREY_300), border_radius=12, padding=10, expand=True, bgcolor=ft.Colors.GREY_50),
            ft.Row([
                question_input,
                ft.IconButton(ft.Icons.SEND_ROUNDED, icon_color=ft.Colors.PURPLE_600, icon_size=32, on_click=get_answer)
            ]),
            teach_container
        ], spacing=10)
        self.page.update()

    def get_motivation(self, e):
        messages = [
            "🌟 تو می‌توانی! به خودت ایمان داشته باش.",
            "💪 ادامه بده، داری عالی پیش می‌ری!",
            "🎯 هر متخصصی روزی یک مبتدی بوده است.",
            "📚 موفقیت حاصل تلاش‌های کوچک اما مداوم روزانه است.",
            "⭐ امروز روز فوق‌العاده‌ای برای یادگیری است.",
            "🔥 به تلاشت ادامه بده، قطعا نتیجه می‌گیری."
        ]
        self.show_toast(random.choice(messages), "info")

    def show_toast(self, message, type="info"):
        color = ft.Colors.BLUE_700
        if type == "success": color = ft.Colors.GREEN_700
        elif type == "error": color = ft.Colors.RED_700
        
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message, color=ft.Colors.WHITE, size=14, weight=ft.FontWeight.W_500),
            bgcolor=color,
            behavior=ft.SnackBarBehavior.FLOATING,
            dismiss_direction=ft.DismissDirection.DOWN
        )
        self.page.snack_bar.open = True
        self.page.update()

def main(page: ft.Page):
    page.window_width = 500
    page.window_height = 700
    page.rtl = True  # ✨ Ensures Persian text layout reads properly from right to left
    
    # Initialize your app class
    app = SchoolSmartApp(page)
    
    # ✨ Explicitly force the browser to draw the elements on first load
    page.update() 

if __name__ == "__main__":
    import os
    
    # Cloud providers like Render assign a dynamic port via the PORT environment variable
    server_port = int(os.getenv("PORT", 8550))
    
    print(f"🚀 Cloud Server Starting on port {server_port}...")
    
    # Setting view=None tells Flet to run purely as a web server without opening a browser window
    ft.app(target=main, port=server_port, view=None)