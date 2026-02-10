from django.core.management.base import BaseCommand
import pandas as pd
from api.models import Pattern

class Command(BaseCommand):
    help = 'Import Rubik patterns from TSV files'

    def handle(self, *args, **kwargs):
        # Объедините части TSV (замените пути на ваши)
        files = ['D:/Diplom/wholelottacube/backend/mosaic_algs-main/front_face_patterns_to_algs_part1.tsv', 'D:/Diplom/wholelottacube/backend/mosaic_algs-main/front_face_patterns_to_algs_part2.tsv', 'D:/Diplom/wholelottacube/backend/mosaic_algs-main/front_face_patterns_to_algs_part3.tsv']  # Или один файл
        df = pd.concat([pd.read_csv(f, sep='\t', header=None, names=['pattern', 'algorithm']) for f in files])
        
        # Импорт в БД (bulk для производительности, т.к. 10M строк)
        patterns = [Pattern(pattern=row['pattern'], algorithm=row['algorithm']) for _, row in df.iterrows()]
        Pattern.objects.bulk_create(patterns, batch_size=10000)  # Пакетами, чтобы не перегрузить память
        self.stdout.write(self.style.SUCCESS(f'Imported {len(patterns)} patterns'))