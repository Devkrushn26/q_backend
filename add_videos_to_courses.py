import os
import django
import shutil
from pathlib import Path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from courses.models import Course, Lesson

# Source video directories
LANET_PATH = Path("D:/LaNet")
AGENTIC_AI_PATH = LANET_PATH / "agentic ai"
REACT_PATH = LANET_PATH / "The Ultimate React Course 2025 React, Next.js, Redux & More"

# Get all video files
agentic_videos = list(AGENTIC_AI_PATH.rglob("*.mp4"))[:10]  # Max 10 videos
react_videos = list(REACT_PATH.rglob("*.mp4"))[:10]  # Max 10 videos

print(f"Found {len(agentic_videos)} videos in Agentic AI course")
print(f"Found {len(react_videos)} videos in React course")

# Get all courses
courses = list(Course.objects.all())
print(f"\nTotal courses in database: {len(courses)}")

# Distribute videos across courses
video_sources = {
    'agentic_ai': agentic_videos,
    'react': react_videos
}

course_video_mapping = [
    ('Complete Python Bootcamp', 'react', 5),
    ('React - The Complete Guide', 'react', 10),
    ('Data Science with Python', 'agentic_ai', 7),
    ('Node.js Backend Development', 'react', 6),
    ('Flutter Mobile Development', 'agentic_ai', 5),
    ('SQL and Database Design', 'react', 5),
    ('Docker and Kubernetes', 'agentic_ai', 8),
    ('JavaScript ES6+ Masterclass', 'react', 7),
]

for course_title, video_source, num_videos in course_video_mapping:
    try:
        course = Course.objects.get(title=course_title)
        lessons = list(Lesson.objects.filter(course=course))
        
        # Get videos for this course
        source_videos = video_sources[video_source]
        videos_to_use = source_videos[:num_videos]
        
        print(f"\n{course.title}:")
        print(f"  Lessons: {len(lessons)}")
        print(f"  Videos to add: {len(videos_to_use)}")
        
        # Create media directory for this course
        course_media_dir = Path(f"media/lessons/{course.id}")
        course_media_dir.mkdir(parents=True, exist_ok=True)
        
        # Add videos to existing lessons or create new ones
        for idx, video_path in enumerate(videos_to_use):
            video_name = video_path.name
            dest_path = course_media_dir / f"lesson_{idx+1}_{video_name}"
            
            # Copy video file
            if not dest_path.exists():
                print(f"  Copying: {video_name[:50]}...")
                shutil.copy2(video_path, dest_path)
            
            # Update or create lesson
            if idx < len(lessons):
                lesson = lessons[idx]
                lesson.video_url = f"lessons/{course.id}/lesson_{idx+1}_{video_name}"
                lesson.save()
                print(f"  ✓ Updated lesson: {lesson.title}")
            else:
                # Create new lesson
                lesson = Lesson.objects.create(
                    course=course,
                    title=f"Lesson {idx+1}: {video_name[:40]}",
                    duration=round(2.0 + (idx * 0.5), 1),
                    video_url=f"lessons/{course.id}/lesson_{idx+1}_{video_name}"
                )
                print(f"  ✓ Created lesson: {lesson.title}")
        
        # Rotate video sources for next course
        video_sources[video_source] = video_sources[video_source][num_videos:] + video_sources[video_source][:num_videos]
        
    except Course.DoesNotExist:
        print(f"✗ Course not found: {course_title}")
    except Exception as e:
        print(f"✗ Error processing {course_title}: {str(e)}")

print("\n✅ Videos added to all courses successfully!")
print(f"\nTotal lessons now: {Lesson.objects.count()}")
