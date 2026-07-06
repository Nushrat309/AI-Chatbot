import { Injectable } from '@nestjs/common';
import { readFileSync } from 'fs';
import { join } from 'path';

@Injectable()
export class AppService {

    getHome() {
        return readFileSync(
            join(__dirname,'..','public','index.html'),
            'utf8'
        );
    }

}