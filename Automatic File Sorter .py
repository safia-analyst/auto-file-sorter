#!/usr/bin/env python
# coding: utf-8

# In[1]:





# In[14]:





# In[ ]:





# In[ ]:





# In[20]:


import os
import shutil

path = r"D:/courses/New folder"   # مسار الملف

# أسماء الفولدرات
folder_names = ['Excel Files', 'Word Files', 'PDF Files', 'CSV Files', 'MP3 Files', 'MP4 Files']

# إنشاء الفولدرات
for folder in folder_names:
    folder_path = os.path.join(path, folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

# فرز ونقل الملفات
for file in os.listdir(path):
    src = os.path.join(path, file)
    if os.path.isfile(src):  # يتأكد إنه ملف
        f = file.lower()
        if f.endswith(".csv"):
            shutil.move(src, os.path.join(path, "CSV Files", file))
        elif f.endswith((".xlsx", ".xls")):
            shutil.move(src, os.path.join(path, "Excel Files", file))
        elif f.endswith(".docx"):
            shutil.move(src, os.path.join(path, "Word Files", file))
        elif f.endswith(".pdf"):
            shutil.move(src, os.path.join(path, "PDF Files", file))
        elif f.endswith(".mp3"):
            shutil.move(src, os.path.join(path, "MP3 Files", file))
        elif f.endswith(".mp4"):
            shutil.move(src, os.path.join(path, "MP4 Files", file))


# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:





# In[ ]:




