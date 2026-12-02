
# from telebot import TeleBot
# from telebot.types import (
#     InlineKeyboardMarkup,
#     InlineKeyboardButton
# )

# from app.config import ADMIN_ID

# from app.keyboards.main_menu import main_menu
# from app.keyboards.events_menu import active_events_menu

# from app.keyboards.workshops_menu import (
#     workshop_registration_menu,
#     workshop_cancel_menu,
#     workshop_contact_menu,
#     workshop_university_menu
# )


# def register_workshops_handler(bot: TeleBot):

#     # اطلاعات موقت کاربران
#     user_data = {}

#     # بازگشت به رویدادهای فعال
#     @bot.message_handler(
#         func=lambda message: message.text == "🔙 بازگشت به رویدادهای فعال"
#     )
#     def back_to_active_events(message):
#         user_data.pop(message.from_user.id, None)
#         bot.send_message(
#             message.chat.id,
#             "🟢 رویدادهای فعال انجمن\n\n"
#             "لطفاً رویداد موردنظر خود را انتخاب کنید:",
#             reply_markup=active_events_menu()
#         )

#     # =====================================
#     # انتخاب بوتکمپ
#     # =====================================

#     @bot.message_handler(
#         func=lambda message:
#         message.text == "🖼 بوتکمپ پردازش تصویر کاربردی"
#     )
#     def select_bootcamp(message):

#         bot.send_message(
#             message.chat.id,

#             "🖼 بوتکمپ پردازش تصویر کاربردی\n\n"

#             "شما در حال پیش‌ثبت‌نام در بوتکمپ پردازش "
#             "تصویر کاربردی هستید.\n\n"

#             "برای آشنایی بیشتر با محتوای دوره، شیوهٔ "
#             "برگزاری و فضای آموزشی آن، جلسهٔ اول "
#             "به‌صورت رایگان برگزار می‌شود تا بتوانید "
#             "پیش از تصمیم‌گیری برای ادامهٔ دوره، "
#             "با جزئیات آن بیشتر آشنا شوید.\n"
#             "مکان: دانشگاه یزد، مرکز نوآوری شهید سامین عابدی (فنی و مهندسی، علوم انسانی)\n"
#             "تاریخ: دوشنبه 9 آذر\n"
#             "زمان: 17:30 تا 19\n\n"

#             "برای آغاز فرایند پیش‌ثبت‌نام، "
#             "دکمهٔ «پیش‌ثبت‌نام بوتکمپ» را انتخاب کنید.",

#             reply_markup=workshop_registration_menu()
#         )

#     # =====================================
#     # بررسی انصراف
#     # =====================================

#     def is_cancelled(message):

#         if message.text == "❌ انصراف":

#             user_data.pop(message.from_user.id, None)

#             bot.send_message(
#                 message.chat.id,
#                 "درخواست پیش‌ثبت‌نام شما لغو شد.",
#                 reply_markup=main_menu()
#             )

#             return True

#         return False

#     # =====================================
#     # شروع پیش ثبت نام بوتکمپ
#     # =====================================

#     @bot.message_handler(
#         func=lambda message:
#         message.text == "📝 پیش‌ثبت‌نام بوتکمپ"
#         and message.chat.type == "private"
#     )
#     def start_registration(message):

#         user_id = message.from_user.id

#         user_data[user_id] = {
#             "full_name": None,
#             "is_student": None,
#             "student_id": None,
#             "phone": None,
#             "university": None
#         }

#         sent = bot.send_message(
#             message.chat.id,
#             "📝 پیش‌ثبت‌نام بوتکمپ پردازش تصویر کاربردی\n\n"
#             "لطفاً نام و نام خانوادگی خود را وارد کنید:",
#             reply_markup=workshop_cancel_menu()
#         )

#         bot.register_next_step_handler(
#             sent,
#             receive_name
#         )

#     # =====================================
#     # دریافت نام و نام خانوادگی
#     # =====================================

#     def receive_name(message):

#         if is_cancelled(message):
#             return

#         user_id = message.from_user.id

#         if user_id not in user_data:
#             return

#         if not message.text:

#             ask_name(message.chat.id)
#             return

#         full_name = message.text.strip()

#         valid_characters = all(
#             char.isalpha()
#             or char.isspace()
#             or char in ["\u200c", "-"]
#             for char in full_name
#         )

#         name_parts = full_name.replace(
#             "\u200c", " "
#         ).split()

#         if not valid_characters or len(name_parts) < 2:

#             bot.send_message(
#                 message.chat.id,
#                 "❌ نام و نام خانوادگی نامعتبر است.\n\n"
#                 "لطفاً نام و نام خانوادگی خود را "
#                 "بدون عدد یا کاراکترهای خاص وارد کنید."
#             )

#             ask_name(message.chat.id)
#             return

#         user_data[user_id]["full_name"] = full_name

#         ask_student_status(message.chat.id)

#     def ask_name(chat_id):

#         sent = bot.send_message(
#             chat_id,
#             "لطفاً نام و نام خانوادگی خود را وارد کنید:",
#             reply_markup=workshop_cancel_menu()
#         )

#         bot.register_next_step_handler(
#             sent,
#             receive_name
#         )

#     # =====================================
#     # پرسش دانشجو بودن
#     # =====================================

#     def ask_student_status(chat_id):

#         keyboard = InlineKeyboardMarkup()

#         keyboard.row(
#             InlineKeyboardButton(
#                 "بله",
#                 callback_data="workshop_student_yes"
#             ),
#             InlineKeyboardButton(
#                 "خیر",
#                 callback_data="workshop_student_no"
#             )
#         )

#         keyboard.row(
#             InlineKeyboardButton(
#                 "❌ انصراف",
#                 callback_data="workshop_student_cancel"
#             )
#         )

#         bot.send_message(
#             chat_id,
#             "🎓 آیا دانشجو هستید؟",
#             reply_markup=keyboard
#         )

#     # =====================================
#     # دریافت پاسخ دانشجو بودن
#     # =====================================

#     @bot.callback_query_handler(
#         func=lambda call:
#         call.data in [
#             "workshop_student_yes",
#             "workshop_student_no",
#             "workshop_student_cancel"
#         ]
#     )
#     def receive_student_status(call):

#         user_id = call.from_user.id
#         chat_id = call.message.chat.id

#         if call.message.chat.type != "private":
#             bot.answer_callback_query(call.id)
#             return

#         if user_id != chat_id:
#             bot.answer_callback_query(call.id)
#             return

#         if user_id not in user_data:
#             bot.answer_callback_query(
#                 call.id,
#                 "این درخواست دیگر معتبر نیست."
#             )
#             return

#         if user_data[user_id]["is_student"] is not None:
#             bot.answer_callback_query(
#                 call.id,
#                 "پاسخ شما قبلاً ثبت شده است."
#             )
#             return

#         bot.answer_callback_query(call.id)

#         if call.data == "workshop_student_cancel":

#             user_data.pop(user_id, None)

#             bot.edit_message_reply_markup(
#                 chat_id,
#                 call.message.message_id,
#                 reply_markup=None
#             )

#             bot.send_message(
#                 chat_id,
#                 "درخواست پیش‌ثبت‌نام شما لغو شد.",
#                 reply_markup=main_menu()
#             )

#             return

#         if call.data == "workshop_student_yes":

#             user_data[user_id]["is_student"] = True

#             sent = bot.send_message(
#                 chat_id,
#                 "لطفاً شماره دانشجویی خود را وارد کنید:",
#                 reply_markup=workshop_cancel_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_student_id
#             )

#         else:

#             user_data[user_id]["is_student"] = False

#             ask_phone(chat_id)

#     # =====================================
#     # دریافت شماره دانشجویی
#     # =====================================

#     def receive_student_id(message):

#         if is_cancelled(message):
#             return

#         user_id = message.from_user.id

#         if user_id not in user_data:
#             return

#         student_id = (
#             message.text.strip()
#             if message.text
#             else ""
#         )

#         if (
#             not student_id.isdigit()
#             or len(set(student_id)) == 1
#         ):

#             bot.send_message(
#                 message.chat.id,
#                 "❌ شماره دانشجویی نامعتبر است.\n\n"
#                 "شماره باید فقط شامل اعداد باشد "
#                 "و تمام ارقام آن یکسان نباشند.\n\n"
#                 "مثال نامعتبر: 00000000 یا 11111111"
#             )

#             sent = bot.send_message(
#                 message.chat.id,
#                 "لطفاً دوباره شماره دانشجویی خود را وارد کنید:",
#                 reply_markup=workshop_cancel_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_student_id
#             )

#             return

#         user_data[user_id]["student_id"] = student_id

#         ask_phone(message.chat.id)

#     # =====================================
#     # درخواست شماره تماس
#     # =====================================

#     def ask_phone(chat_id):

#         sent = bot.send_message(
#             chat_id,
#             "📱 لطفاً شماره تماس خود را با استفاده "
#             "از دکمه زیر ارسال کنید:",
#             reply_markup=workshop_contact_menu()
#         )

#         bot.register_next_step_handler(
#             sent,
#             receive_phone
#         )

#     # =====================================
#     # دریافت شماره تماس
#     # =====================================

#     def receive_phone(message):

#         if is_cancelled(message):
#             return

#         user_id = message.from_user.id

#         if user_id not in user_data:
#             return

#         contact = message.contact

#         if not contact:

#             sent = bot.send_message(
#                 message.chat.id,
#                 "❌ لطفاً شماره تماس را فقط از طریق "
#                 "دکمه ارسال شماره تماس بفرستید.",
#                 reply_markup=workshop_contact_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_phone
#             )

#             return

#         if (
#             contact.user_id is not None
#             and contact.user_id != user_id
#         ):

#             sent = bot.send_message(
#                 message.chat.id,
#                 "❌ لطفاً شماره تماس متعلق به خودتان "
#                 "را ارسال کنید.",
#                 reply_markup=workshop_contact_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_phone
#             )

#             return

#         user_data[user_id]["phone"] = contact.phone_number

#         if user_data[user_id]["is_student"]:

#             ask_university(message.chat.id)

#         else:

#             finish_registration(message)

#     # =====================================
#     # انتخاب دانشگاه
#     # =====================================

#     def ask_university(chat_id):

#         sent = bot.send_message(
#             chat_id,
#             "🎓 لطفاً دانشگاه محل تحصیل خود را انتخاب کنید:",
#             reply_markup=workshop_university_menu()
#         )

#         bot.register_next_step_handler(
#             sent,
#             receive_university
#         )

#     # =====================================
#     # دریافت دانشگاه
#     # =====================================

#     def receive_university(message):

#         if is_cancelled(message):
#             return

#         user_id = message.from_user.id

#         if user_id not in user_data:
#             return

#         university = message.text

#         valid_universities = [
#             "دانشگاه یزد",
#             "علم و هنر",
#             "دانشگاه آزاد",
#             "سایر"
#         ]

#         if university not in valid_universities:

#             sent = bot.send_message(
#                 message.chat.id,
#                 "❌ لطفاً یکی از گزینه‌های موجود را انتخاب کنید:",
#                 reply_markup=workshop_university_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_university
#             )

#             return

#         if university == "سایر":

#             sent = bot.send_message(
#                 message.chat.id,
#                 "لطفاً نام دانشگاه خود را وارد کنید:",
#                 reply_markup=workshop_cancel_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_other_university
#             )

#             return

#         user_data[user_id]["university"] = university

#         finish_registration(message)

#     # =====================================
#     # دریافت نام سایر دانشگاه ها
#     # =====================================

#     def receive_other_university(message):

#         if is_cancelled(message):
#             return

#         user_id = message.from_user.id

#         if user_id not in user_data:
#             return

#         if not message.text or not message.text.strip():

#             sent = bot.send_message(
#                 message.chat.id,
#                 "لطفاً نام دانشگاه خود را وارد کنید:",
#                 reply_markup=workshop_cancel_menu()
#             )

#             bot.register_next_step_handler(
#                 sent,
#                 receive_other_university
#             )

#             return

#         user_data[user_id]["university"] = (
#             message.text.strip()
#         )

#         finish_registration(message)

#     # =====================================
#     # تکمیل و ارسال اطلاعات
#     # =====================================

#     def finish_registration(message):

#         user_id = message.from_user.id

#         data = user_data.get(user_id)

#         if not data:
#             return

#         user = message.from_user

#         username = (
#             f"@{user.username}"
#             if user.username
#             else "ندارد"
#         )

#         student_status = (
#             "بله"
#             if data["is_student"]
#             else "خیر"
#         )

#         admin_message = (
#             "📝 پیش‌ثبت‌نام جدید بوتکمپ پردازش تصویر کاربردی\n\n"

#             f"👤 نام و نام خانوادگی: {data['full_name']}\n"

#             f"🎓 دانشجو: {student_status}\n"

#             f"🆔 شماره دانشجویی: "
#             f"{data['student_id'] or 'ندارد'}\n"

#             f"📱 شماره تماس: {data['phone']}\n"

#             f"🏛 دانشگاه: "
#             f"{data['university'] or 'ندارد'}\n\n"

#             f"🔗 Username: {username}\n"

#             f"🆔 Telegram ID: {user.id}"
#         )

#         try:

#             bot.send_message(
#                 ADMIN_ID,
#                 admin_message
#             )

#         except Exception:

#             bot.send_message(
#                 message.chat.id,
#                 "❌ هنگام ارسال اطلاعات مشکلی پیش آمد.\n"
#                 "لطفاً کمی بعد دوباره تلاش کنید.",
#                 reply_markup=main_menu()
#             )

#             user_data.pop(user_id, None)
#             return

#         user_data.pop(user_id, None)

#         bot.send_message(
#             message.chat.id,
#             "🎉 پیش‌ثبت‌نام شما با موفقیت انجام شد!\n\n"
#             "اطلاعات شما برای مسئول ثبت‌نام ارسال شد.\n\n"
#             "از علاقه‌مندی شما به بوتکمپ پردازش تصویر "
#             "کاربردی سپاسگزاریم.",
#             reply_markup=main_menu()
#         )
