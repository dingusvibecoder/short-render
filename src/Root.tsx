import React from 'react';
import {Composition} from 'remotion';
import {Fine} from './fine/Full';
export const Root: React.FC = () => <Composition id="Fine" component={Fine} width={1080} height={1920} fps={30} durationInFrames={1600} />;
